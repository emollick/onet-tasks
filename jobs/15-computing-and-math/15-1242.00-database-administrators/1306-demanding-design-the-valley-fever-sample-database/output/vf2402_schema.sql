-- ============================================================================
-- VF-24-02 sample database: data model
-- Encanto Veterinary Biorepository, written to DB-STD-03 version 3
--
-- Run once on an empty PostgreSQL 16 database:
--   psql -X -v ON_ERROR_STOP=1 -d <database> -f vf2402_schema.sql
--
-- Creates schema vf2402: tables, constraints, lookup rows, indexes, triggers,
-- functions, views and comments. No study data is loaded by this script.
--
-- Time: every moment is stored as timestamptz. "Phoenix" below means the wall
-- clock in the receiving room (America/Phoenix, no daylight saving).
-- "As of" a date means close of business that day in Phoenix, taken as midnight.
-- ============================================================================
\set ON_ERROR_STOP on

BEGIN;

CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE SCHEMA vf2402;
COMMENT ON SCHEMA vf2402 IS 'Study VF-24-02, canine Valley fever: dogs, owner consent, draws, vials, storage, shipments and serology.';

SET LOCAL search_path = vf2402, public;


-- ############################################################################
-- 1. LOOKUP TABLES
-- ############################################################################

CREATE TABLE time_zone (
    time_zone_id    text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT time_zone_pk PRIMARY KEY (time_zone_id)
);
COMMENT ON TABLE  time_zone IS 'The clocks used by the clinics and the receiving room.';
COMMENT ON COLUMN time_zone.time_zone_id IS 'Standard name of the time zone as PostgreSQL knows it. Comes from outside (IANA list).';
COMMENT ON COLUMN time_zone.description IS 'What the zone means in practice, including whether it changes for daylight saving.';
INSERT INTO time_zone VALUES
    ('America/Phoenix', 'Arizona time. No daylight saving.'),
    ('America/Denver',  'Mountain time with daylight saving: New Mexico and the Navajo Nation.');

CREATE TABLE breed (
    breed_id    integer GENERATED ALWAYS AS IDENTITY,
    breed_name  text NOT NULL,
    CONSTRAINT breed_pk PRIMARY KEY (breed_id),
    CONSTRAINT breed_name_uq UNIQUE (breed_name)
);
COMMENT ON TABLE  breed IS 'Dog breeds, one spelling each.';
COMMENT ON COLUMN breed.breed_id IS 'Breed number. Generated.';
COMMENT ON COLUMN breed.breed_name IS 'Full breed name. Short forms in the workbook (Lab, Pit Bull, Ger. Shepherd, Golden Ret.) are loaded under the full name.';
INSERT INTO breed (breed_name) VALUES
    ('Australian Shepherd'), ('Beagle'), ('Blue Heeler'), ('Border Collie'), ('Boxer'), ('Chihuahua'),
    ('Dachshund'), ('Doberman'), ('German Shepherd'), ('Golden Retriever'), ('Great Dane'), ('Husky'),
    ('Labrador Retriever'), ('Mixed'), ('Pit Bull Terrier'), ('Pointer');

CREATE TABLE sex_status (
    sex_status_id    text NOT NULL,
    sex_status_name  text NOT NULL,
    CONSTRAINT sex_status_pk PRIMARY KEY (sex_status_id),
    CONSTRAINT sex_status_name_uq UNIQUE (sex_status_name)
);
COMMENT ON TABLE  sex_status IS 'Sex of the dog and whether it has been spayed or neutered.';
COMMENT ON COLUMN sex_status.sex_status_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN sex_status.sex_status_name IS 'The code in words.';
INSERT INTO sex_status VALUES
    ('F', 'Female'), ('FS', 'Female, spayed'), ('M', 'Male'), ('MN', 'Male, neutered');

CREATE TABLE dog_match_basis (
    dog_match_basis_id  text NOT NULL,
    description         text NOT NULL,
    CONSTRAINT dog_match_basis_pk PRIMARY KEY (dog_match_basis_id)
);
COMMENT ON TABLE  dog_match_basis IS 'How we decided which dog a subject number belongs to.';
COMMENT ON COLUMN dog_match_basis.dog_match_basis_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN dog_match_basis.description IS 'What the code means.';
INSERT INTO dog_match_basis VALUES
    ('FIRST',     'First subject number given to this dog'),
    ('MICROCHIP', 'Same full microchip number as an earlier subject number'),
    ('DETAILS',   'Same name, breed, birth date, sex and owner phone as an earlier subject number; microchip still to be read again');

CREATE TABLE ownership_notice_type (
    ownership_notice_type_id  text NOT NULL,
    description               text NOT NULL,
    CONSTRAINT ownership_notice_type_pk PRIMARY KEY (ownership_notice_type_id)
);
COMMENT ON TABLE  ownership_notice_type IS 'How we learned that a dog went to a new owner.';
COMMENT ON COLUMN ownership_notice_type.ownership_notice_type_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN ownership_notice_type.description IS 'The wording used in the workbook.';
INSERT INTO ownership_notice_type VALUES
    ('VISIT', 'New owner at visit'), ('CLINIC_PHONE', 'Clinic phoned'), ('OWNER_EMAIL', 'Old owner emailed clinic');

CREATE TABLE consent_form_version (
    consent_form_version_id       text NOT NULL,
    in_use_from                   date NOT NULL,
    in_use_to                     date,
    has_tick_boxes                boolean NOT NULL,
    withdrawal_stops_pooled_serum boolean NOT NULL,
    CONSTRAINT consent_form_version_pk PRIMARY KEY (consent_form_version_id),
    CONSTRAINT consent_form_version_ticks_uq UNIQUE (consent_form_version_id, has_tick_boxes),
    CONSTRAINT consent_form_version_dates_ck CHECK (in_use_to >= in_use_from)
);
COMMENT ON TABLE  consent_form_version IS 'The printed owner consent forms and what each one says. A new form is a new row.';
COMMENT ON COLUMN consent_form_version.consent_form_version_id IS 'Version printed on the form. Comes from outside (Palo Cristi).';
COMMENT ON COLUMN consent_form_version.in_use_from IS 'First day the form was in use.';
COMMENT ON COLUMN consent_form_version.in_use_to IS 'Last day the form was in use. Empty while it is the current form.';
COMMENT ON COLUMN consent_form_version.has_tick_boxes IS 'Yes if the owner ticks the extra uses. No for form 1.2, which forbids genetic testing and other laboratories outright.';
COMMENT ON COLUMN consent_form_version.withdrawal_stops_pooled_serum IS 'Yes if a withdrawal also stops serum already mixed with other dogs (form 1.2, item 8). No if serum mixed before the notice stays in use (form 2.0, item 7).';
INSERT INTO consent_form_version VALUES
    ('1.2', '2024-03-04', '2025-01-12', false, true),
    ('2.0', '2025-01-13', NULL,         true,  false);

CREATE TABLE consent_signing_reason (
    consent_signing_reason_id  text NOT NULL,
    description                text NOT NULL,
    CONSTRAINT consent_signing_reason_pk PRIMARY KEY (consent_signing_reason_id)
);
COMMENT ON TABLE  consent_signing_reason IS 'Why a consent form was signed.';
COMMENT ON COLUMN consent_signing_reason.consent_signing_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN consent_signing_reason.description IS 'What the code means.';
INSERT INTO consent_signing_reason VALUES
    ('ENROLMENT', 'Signed when the subject number was enrolled'),
    ('RE_SIGNED', 'Same owner re-signed on a new form'),
    ('NEW_OWNER', 'Signed by a new owner');

CREATE TABLE visit (
    visit_id                text NOT NULL,
    visit_name              text NOT NULL,
    months_after_enrolment  integer NOT NULL,
    CONSTRAINT visit_pk PRIMARY KEY (visit_id),
    CONSTRAINT visit_name_uq UNIQUE (visit_name),
    CONSTRAINT visit_months_uq UNIQUE (months_after_enrolment)
);
COMMENT ON TABLE  visit IS 'The planned study visits.';
COMMENT ON COLUMN visit.visit_id IS 'Visit code used in the monthly extract. Comes from outside (Palo Cristi layout 1.4).';
COMMENT ON COLUMN visit.visit_name IS 'Visit name used in the workbook.';
COMMENT ON COLUMN visit.months_after_enrolment IS 'Months after enrolment when the visit is due.';
INSERT INTO visit VALUES ('ENR', 'Enrolment', 0), ('M03', 'Month 3', 3), ('M06', 'Month 6', 6), ('M12', 'Month 12', 12);

CREATE TABLE carrier (
    carrier_id    integer GENERATED ALWAYS AS IDENTITY,
    carrier_name  text NOT NULL,
    CONSTRAINT carrier_pk PRIMARY KEY (carrier_id),
    CONSTRAINT carrier_name_uq UNIQUE (carrier_name)
);
COMMENT ON TABLE  carrier IS 'Who brings tubes from the clinics.';
COMMENT ON COLUMN carrier.carrier_id IS 'Carrier number. Generated.';
COMMENT ON COLUMN carrier.carrier_name IS 'Name of the carrier.';
INSERT INTO carrier (carrier_name) VALUES ('Encanto van'), ('Sun Route Courier'), ('High Desert Delivery');

CREATE TABLE sample_type (
    sample_type_id    text NOT NULL,
    sample_type_name  text NOT NULL,
    CONSTRAINT sample_type_pk PRIMARY KEY (sample_type_id),
    CONSTRAINT sample_type_name_uq UNIQUE (sample_type_name)
);
COMMENT ON TABLE  sample_type IS 'What is in a vial, and what a box is for.';
COMMENT ON COLUMN sample_type.sample_type_id IS 'Code used in the workbook and the extract. Comes from outside.';
COMMENT ON COLUMN sample_type.sample_type_name IS 'The code in words.';
INSERT INTO sample_type VALUES
    ('SER', 'Serum'), ('EDT', 'Whole blood in EDTA'), ('DNA', 'Extracted DNA'),
    ('POOL', 'Mixing tube for a pooled serum (never stored)');

CREATE TABLE vial_condition (
    vial_condition_id  text NOT NULL,
    description        text NOT NULL,
    CONSTRAINT vial_condition_pk PRIMARY KEY (vial_condition_id)
);
COMMENT ON TABLE  vial_condition IS 'Remarks the lab makes about a vial.';
COMMENT ON COLUMN vial_condition.vial_condition_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN vial_condition.description IS 'The remark as written in the workbook.';
INSERT INTO vial_condition VALUES
    ('CAP_REPLACED', 'cap replaced'), ('HEMOLYZED', 'slightly hemolyzed'), ('LABEL_SMUDGED', 'label smudged'),
    ('LIPEMIC', 'lipemic'), ('SHORT_FILL', 'short fill');

CREATE TABLE departure_type (
    departure_type_id    text NOT NULL,
    departure_type_name  text NOT NULL,
    CONSTRAINT departure_type_pk PRIMARY KEY (departure_type_id),
    CONSTRAINT departure_type_name_uq UNIQUE (departure_type_name)
);
COMMENT ON TABLE  departure_type IS 'The ways a vial leaves stock. A vial with no departure is on hand.';
COMMENT ON COLUMN departure_type.departure_type_id IS 'Status code used in the monthly extract. Comes from outside (Palo Cristi layout 1.4).';
COMMENT ON COLUMN departure_type.departure_type_name IS 'Status wording used in the workbook.';
INSERT INTO departure_type VALUES ('S', 'Shipped'), ('U', 'Used up'), ('D', 'Destroyed');

CREATE TABLE thaw_reason (
    thaw_reason_id  text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT thaw_reason_pk PRIMARY KEY (thaw_reason_id)
);
COMMENT ON TABLE  thaw_reason IS 'Why a vial was brought out and thawed on the bench.';
COMMENT ON COLUMN thaw_reason.thaw_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN thaw_reason.description IS 'The wording used in the thaw log.';
INSERT INTO thaw_reason VALUES
    ('ASSAY', 'Assay rerun'), ('QC', 'QC'), ('VOLUME', 'Volume check'), ('ALIQUOT', 'Sub-aliquot'),
    ('DNA', 'DNA extraction'), ('POOL', 'Mixed into a pool');

CREATE TABLE move_reason (
    move_reason_id  text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT move_reason_pk PRIMARY KEY (move_reason_id)
);
COMMENT ON TABLE  move_reason IS 'Why a box or a single vial was moved.';
COMMENT ON COLUMN move_reason.move_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN move_reason.description IS 'The wording used in the moves log.';
INSERT INTO move_reason VALUES
    ('BOX_FULL', 'Box full'), ('CONSOLIDATE', 'Consolidating'), ('WRONG_BOX', 'Returned to wrong box, refiled'),
    ('SPACE', 'Space'), ('DEFROST', 'Defrost'), ('SORT', 'Sorting by type'),
    ('FREEZER_ALARM', 'Freezer alarm'), ('FREEZER_REPAIRED', 'Freezer repaired');

CREATE TABLE reading_mode (
    reading_mode_id  text NOT NULL,
    description      text NOT NULL,
    CONSTRAINT reading_mode_pk PRIMARY KEY (reading_mode_id)
);
COMMENT ON TABLE  reading_mode IS 'Why the freezer monitor saved a reading.';
COMMENT ON COLUMN reading_mode.reading_mode_id IS 'Code in the monitor file. Comes from outside.';
COMMENT ON COLUMN reading_mode.description IS 'What the code means.';
INSERT INTO reading_mode VALUES ('routine', 'Saved every four hours'), ('alarm', 'Saved every two minutes while the probe is in alarm');

CREATE TABLE laboratory (
    laboratory_id         integer GENERATED ALWAYS AS IDENTITY,
    laboratory_name       text NOT NULL,
    is_other_laboratory   boolean NOT NULL,
    CONSTRAINT laboratory_pk PRIMARY KEY (laboratory_id),
    CONSTRAINT laboratory_name_uq UNIQUE (laboratory_name)
);
COMMENT ON TABLE  laboratory IS 'Places we ship vials to.';
COMMENT ON COLUMN laboratory.laboratory_id IS 'Laboratory number. Generated.';
COMMENT ON COLUMN laboratory.laboratory_name IS 'Name as written on the shipment.';
COMMENT ON COLUMN laboratory.is_other_laboratory IS 'Yes if the consent forms count it as another laboratory. No for Encanto and Palo Cristi, which the forms name.';
INSERT INTO laboratory (laboratory_name, is_other_laboratory) VALUES
    ('Palo Cristi Animal Health', false), ('Rincon Genomics', true), ('Dos Cabezas Assay Works', true);

CREATE TABLE shipment_purpose (
    shipment_purpose_id  text NOT NULL,
    description          text NOT NULL,
    is_genetic_testing   boolean NOT NULL,
    CONSTRAINT shipment_purpose_pk PRIMARY KEY (shipment_purpose_id)
);
COMMENT ON TABLE  shipment_purpose IS 'What a shipment is for.';
COMMENT ON COLUMN shipment_purpose.shipment_purpose_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN shipment_purpose.description IS 'The wording used on the shipment.';
COMMENT ON COLUMN shipment_purpose.is_genetic_testing IS 'Yes if the owner must have allowed genetic testing.';
INSERT INTO shipment_purpose VALUES
    ('CONFIRM', 'Confirmatory serology', false), ('GENETIC', 'Genetic', true), ('ASSAY_DEV', 'Assay development', false);

CREATE TABLE serology_test (
    serology_test_id  text NOT NULL,
    description       text NOT NULL,
    CONSTRAINT serology_test_pk PRIMARY KEY (serology_test_id)
);
COMMENT ON TABLE  serology_test IS 'The antibody tests reported for each draw.';
COMMENT ON COLUMN serology_test.serology_test_id IS 'Test name on the report. Comes from outside.';
COMMENT ON COLUMN serology_test.description IS 'What the test reports.';
INSERT INTO serology_test VALUES ('IgG', 'IgG antibody, reported as a titer'), ('IgM', 'IgM antibody, reported as positive or negative');

CREATE TABLE serology_outcome (
    serology_outcome_id  integer GENERATED ALWAYS AS IDENTITY,
    serology_test_id     text NOT NULL,
    outcome_as_reported  text NOT NULL,
    titer_reading        integer,
    description          text NOT NULL,
    CONSTRAINT serology_outcome_pk PRIMARY KEY (serology_outcome_id),
    CONSTRAINT serology_outcome_reported_uq UNIQUE (serology_test_id, outcome_as_reported),
    CONSTRAINT serology_outcome_test_uq UNIQUE (serology_outcome_id, serology_test_id),
    CONSTRAINT serology_outcome_serology_test_fk FOREIGN KEY (serology_test_id) REFERENCES serology_test (serology_test_id),
    CONSTRAINT serology_outcome_titer_ck CHECK (titer_reading BETWEEN 1 AND 256)
);
COMMENT ON TABLE  serology_outcome IS 'Every result the laboratory can report, and the number to use when titers are compared.';
COMMENT ON COLUMN serology_outcome.serology_outcome_id IS 'Outcome number. Generated.';
COMMENT ON COLUMN serology_outcome.serology_test_id IS 'The test this outcome belongs to.';
COMMENT ON COLUMN serology_outcome.outcome_as_reported IS 'The result exactly as printed on the report, including < and >=.';
COMMENT ON COLUMN serology_outcome.titer_reading IS 'Second half of the titer, for comparing: 1:16 is 16, <1:2 is read as 1 and >=1:256 as 256. Empty when the result is not a titer.';
COMMENT ON COLUMN serology_outcome.description IS 'The result in words.';
INSERT INTO serology_outcome (serology_test_id, outcome_as_reported, titer_reading, description) VALUES
    ('IgG', '<1:2', 1, 'Below the lowest dilution tested; read as 1:1'),
    ('IgG', '1:2', 2, 'Titer 1:2'), ('IgG', '1:4', 4, 'Titer 1:4'), ('IgG', '1:8', 8, 'Titer 1:8'),
    ('IgG', '1:16', 16, 'Titer 1:16'), ('IgG', '1:32', 32, 'Titer 1:32'), ('IgG', '1:64', 64, 'Titer 1:64'),
    ('IgG', '1:128', 128, 'Titer 1:128'), ('IgG', '>=1:256', 256, 'At or above the highest dilution tested; read as 1:256'),
    ('IgG', 'AC', NULL, 'No titer could be read. Taken to mean anticomplementary; to be confirmed'),
    ('IgM', 'Pos', NULL, 'Positive'), ('IgM', 'Neg', NULL, 'Negative');


-- ############################################################################
-- 2. CLINICS, DOGS AND OWNERS
-- ############################################################################

CREATE TABLE staff_member (
    staff_member_id  integer GENERATED ALWAYS AS IDENTITY,
    staff_name       text NOT NULL,
    CONSTRAINT staff_member_pk PRIMARY KEY (staff_member_id),
    CONSTRAINT staff_member_name_uq UNIQUE (staff_name)
);
COMMENT ON TABLE  staff_member IS 'Encanto staff who thaw, mix and move samples.';
COMMENT ON COLUMN staff_member.staff_member_id IS 'Staff number in this database. Generated.';
COMMENT ON COLUMN staff_member.staff_name IS 'Initial and last name as written in the logs.';

CREATE TABLE clinic (
    clinic_id       text NOT NULL,
    clinic_name     text NOT NULL,
    street_address  text NOT NULL,
    town            text NOT NULL,
    state_code      text NOT NULL,
    zip_code        text NOT NULL,
    phone_number    text NOT NULL,
    signed_up_on    date NOT NULL,
    time_zone_id    text NOT NULL,
    CONSTRAINT clinic_pk PRIMARY KEY (clinic_id),
    CONSTRAINT clinic_name_uq UNIQUE (clinic_name),
    CONSTRAINT clinic_time_zone_fk FOREIGN KEY (time_zone_id) REFERENCES time_zone (time_zone_id),
    CONSTRAINT clinic_id_ck CHECK (clinic_id ~ '^[A-Z]{3}$'),
    CONSTRAINT clinic_state_code_ck CHECK (state_code ~ '^[A-Z]{2}$'),
    CONSTRAINT clinic_zip_code_ck CHECK (zip_code ~ '^[0-9]{5}$')
);
COMMENT ON TABLE  clinic IS 'Veterinary clinics that enrol dogs and take draws.';
COMMENT ON COLUMN clinic.clinic_id IS 'Three letter clinic code that starts each subject number. Comes from outside.';
COMMENT ON COLUMN clinic.clinic_name IS 'Name of the clinic.';
COMMENT ON COLUMN clinic.street_address IS 'Street address.';
COMMENT ON COLUMN clinic.town IS 'Town.';
COMMENT ON COLUMN clinic.state_code IS 'Two letter state.';
COMMENT ON COLUMN clinic.zip_code IS 'ZIP code, kept as text so leading zeros stay.';
COMMENT ON COLUMN clinic.phone_number IS 'Clinic phone.';
COMMENT ON COLUMN clinic.signed_up_on IS 'Day the clinic joined the study.';
COMMENT ON COLUMN clinic.time_zone_id IS 'The clock on the clinic wall. Tube cards are written by this clock. CHI and GAL are an hour ahead of Phoenix from March to November.';

CREATE TABLE dog (
    dog_id            integer GENERATED ALWAYS AS IDENTITY,
    dog_name          text NOT NULL,
    breed_id          integer NOT NULL,
    sex_status_id     text NOT NULL,
    birth_date        date NOT NULL,
    microchip_number  text,
    CONSTRAINT dog_pk PRIMARY KEY (dog_id),
    CONSTRAINT dog_microchip_number_uq UNIQUE (microchip_number),
    CONSTRAINT dog_breed_fk FOREIGN KEY (breed_id) REFERENCES breed (breed_id),
    CONSTRAINT dog_sex_status_fk FOREIGN KEY (sex_status_id) REFERENCES sex_status (sex_status_id),
    CONSTRAINT dog_microchip_number_ck CHECK (microchip_number ~ '^[0-9]{15}$' AND microchip_number !~ '0{9}$')
);
COMMENT ON TABLE  dog IS 'One row for each real dog, however many subject numbers it has been given.';
COMMENT ON COLUMN dog.dog_id IS 'Dog number in this database. Generated.';
COMMENT ON COLUMN dog.dog_name IS 'Name of the dog.';
COMMENT ON COLUMN dog.breed_id IS 'Breed.';
COMMENT ON COLUMN dog.sex_status_id IS 'Sex, and whether spayed or neutered.';
COMMENT ON COLUMN dog.birth_date IS 'Birth date given by the owner.';
COMMENT ON COLUMN dog.microchip_number IS 'Full 15 digit microchip number. Empty if the dog has none on file or the copy we have lost its last nine digits.';

CREATE TABLE subject (
    subject_id             text NOT NULL,
    dog_id                 integer NOT NULL,
    dog_match_basis_id     text NOT NULL,
    clinic_id              text NOT NULL,
    enrolled_on            date NOT NULL,
    enrolment_weight_kg    numeric(5,1) NOT NULL,
    microchip_as_recorded  text,
    CONSTRAINT subject_pk PRIMARY KEY (subject_id),
    CONSTRAINT subject_dog_uq UNIQUE (subject_id, dog_id),
    CONSTRAINT subject_dog_fk FOREIGN KEY (dog_id) REFERENCES dog (dog_id),
    CONSTRAINT subject_dog_match_basis_fk FOREIGN KEY (dog_match_basis_id) REFERENCES dog_match_basis (dog_match_basis_id),
    CONSTRAINT subject_clinic_fk FOREIGN KEY (clinic_id) REFERENCES clinic (clinic_id),
    CONSTRAINT subject_id_ck CHECK (subject_id ~ '^[A-Z]{3}-[0-9]{3}$' AND left(subject_id, 3) = clinic_id),
    CONSTRAINT subject_enrolment_weight_ck CHECK (enrolment_weight_kg > 0)
);
COMMENT ON TABLE  subject IS 'An enrolment of a dog at a clinic. A dog that enrols at a second clinic gets a second subject number.';
COMMENT ON COLUMN subject.subject_id IS 'Subject number on the enrolment list. Comes from outside (the clinic).';
COMMENT ON COLUMN subject.dog_id IS 'The dog this subject number belongs to.';
COMMENT ON COLUMN subject.dog_match_basis_id IS 'How we decided it is that dog.';
COMMENT ON COLUMN subject.clinic_id IS 'Clinic that enrolled the dog and takes its draws under this number.';
COMMENT ON COLUMN subject.enrolled_on IS 'Day of enrolment.';
COMMENT ON COLUMN subject.enrolment_weight_kg IS 'Weight on the day of enrolment, in kilograms.';
COMMENT ON COLUMN subject.microchip_as_recorded IS 'Microchip number exactly as it stood in the workbook, including the 37 whose last nine digits became zeros. Kept until the chips are read again.';

CREATE TABLE owner (
    owner_id             integer GENERATED ALWAYS AS IDENTITY,
    initials             text NOT NULL,
    mobile_phone_number  text NOT NULL,
    CONSTRAINT owner_pk PRIMARY KEY (owner_id)
);
COMMENT ON TABLE  owner IS 'One row for each real person who owns or has owned a study dog. Personal data: do not send outside Encanto and Palo Cristi.';
COMMENT ON COLUMN owner.owner_id IS 'Person number in this database. Generated.';
COMMENT ON COLUMN owner.initials IS 'Initials of the owner.';
COMMENT ON COLUMN owner.mobile_phone_number IS 'Mobile number. Personal data.';

CREATE TABLE owner_number (
    owner_number_id  text NOT NULL,
    owner_id         integer NOT NULL,
    town             text NOT NULL,
    state_code       text NOT NULL,
    zip_code         text NOT NULL,
    CONSTRAINT owner_number_pk PRIMARY KEY (owner_number_id),
    CONSTRAINT owner_number_owner_fk FOREIGN KEY (owner_id) REFERENCES owner (owner_id),
    CONSTRAINT owner_number_id_ck CHECK (owner_number_id ~ '^OW-[0-9]{4}$'),
    CONSTRAINT owner_number_state_code_ck CHECK (state_code ~ '^[A-Z]{2}$'),
    CONSTRAINT owner_number_zip_code_ck CHECK (zip_code ~ '^[0-9]{5}$')
);
COMMENT ON TABLE  owner_number IS 'Owner numbers given out by the clinics. A person who enrols a dog at two clinics has two.';
COMMENT ON COLUMN owner_number.owner_number_id IS 'Owner number on the consent form. Comes from outside.';
COMMENT ON COLUMN owner_number.owner_id IS 'The person the number belongs to.';
COMMENT ON COLUMN owner_number.town IS 'Town given when this owner number was issued.';
COMMENT ON COLUMN owner_number.state_code IS 'State given when this owner number was issued.';
COMMENT ON COLUMN owner_number.zip_code IS 'ZIP code given when this owner number was issued.';

CREATE TABLE dog_ownership (
    dog_ownership_id          integer GENERATED ALWAYS AS IDENTITY,
    dog_id                    integer NOT NULL,
    owner_id                  integer NOT NULL,
    owned_from                date,
    owned_until               date,
    ownership_notice_type_id  text,
    CONSTRAINT dog_ownership_pk PRIMARY KEY (dog_ownership_id),
    CONSTRAINT dog_ownership_dog_uq UNIQUE (dog_ownership_id, dog_id),
    CONSTRAINT dog_ownership_dog_fk FOREIGN KEY (dog_id) REFERENCES dog (dog_id),
    CONSTRAINT dog_ownership_owner_fk FOREIGN KEY (owner_id) REFERENCES owner (owner_id),
    CONSTRAINT dog_ownership_notice_type_fk FOREIGN KEY (ownership_notice_type_id) REFERENCES ownership_notice_type (ownership_notice_type_id),
    CONSTRAINT dog_ownership_dates_ck CHECK (owned_until > owned_from),
    CONSTRAINT dog_ownership_notice_ck CHECK (ownership_notice_type_id IS NULL OR owned_from IS NOT NULL),
    CONSTRAINT dog_ownership_one_owner_ex EXCLUDE USING gist (dog_id WITH =, daterange(owned_from, owned_until) WITH &&) DEFERRABLE INITIALLY IMMEDIATE
);
COMMENT ON TABLE  dog_ownership IS 'Who owned a dog, and from when to when. Consent follows the person who owned the dog on the day of the draw.';
COMMENT ON COLUMN dog_ownership.dog_ownership_id IS 'Ownership number. Generated.';
COMMENT ON COLUMN dog_ownership.dog_id IS 'The dog.';
COMMENT ON COLUMN dog_ownership.owner_id IS 'The owner during this time.';
COMMENT ON COLUMN dog_ownership.owned_from IS 'Day the dog came to this owner. Empty for the owner at first enrolment.';
COMMENT ON COLUMN dog_ownership.owned_until IS 'Day the dog went to the next owner; that day belongs to the next owner. Empty while still the owner.';
COMMENT ON COLUMN dog_ownership.ownership_notice_type_id IS 'How we learned the dog had come to this owner. Empty for the owner at first enrolment.';


-- ############################################################################
-- 3. OWNER CONSENT
-- ############################################################################

CREATE TABLE signed_consent (
    signed_consent_id           integer GENERATED ALWAYS AS IDENTITY,
    tracker_row_number          integer,
    subject_id                  text NOT NULL,
    dog_id                      integer NOT NULL,
    dog_ownership_id            integer NOT NULL,
    owner_number_id             text NOT NULL,
    consent_form_version_id     text NOT NULL,
    consent_signing_reason_id   text NOT NULL,
    signed_on                   date NOT NULL,
    allows_genetic_testing      boolean,
    allows_other_laboratories   boolean,
    allows_keeping_after_study  boolean,
    covers_earlier_samples      boolean,
    has_tick_boxes              boolean NOT NULL GENERATED ALWAYS AS (allows_genetic_testing IS NOT NULL) STORED,
    CONSTRAINT signed_consent_pk PRIMARY KEY (signed_consent_id),
    CONSTRAINT signed_consent_tracker_row_uq UNIQUE (tracker_row_number),
    CONSTRAINT signed_consent_subject_fk FOREIGN KEY (subject_id, dog_id) REFERENCES subject (subject_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT signed_consent_dog_ownership_fk FOREIGN KEY (dog_ownership_id, dog_id) REFERENCES dog_ownership (dog_ownership_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT signed_consent_owner_number_fk FOREIGN KEY (owner_number_id) REFERENCES owner_number (owner_number_id),
    CONSTRAINT signed_consent_form_version_fk FOREIGN KEY (consent_form_version_id, has_tick_boxes) REFERENCES consent_form_version (consent_form_version_id, has_tick_boxes),
    CONSTRAINT signed_consent_signing_reason_fk FOREIGN KEY (consent_signing_reason_id) REFERENCES consent_signing_reason (consent_signing_reason_id),
    CONSTRAINT signed_consent_ticks_ck CHECK (num_nulls(allows_genetic_testing, allows_other_laboratories, allows_keeping_after_study, covers_earlier_samples) IN (0, 4))
);
COMMENT ON TABLE  signed_consent IS 'Every consent form an owner has signed. Old forms are kept, because samples can stay under them.';
COMMENT ON COLUMN signed_consent.signed_consent_id IS 'Consent number. Generated.';
COMMENT ON COLUMN signed_consent.tracker_row_number IS 'Row number in the old consent tracker. Empty for forms entered straight into this database.';
COMMENT ON COLUMN signed_consent.subject_id IS 'Subject number written on the form. The form covers the dog, not only this number.';
COMMENT ON COLUMN signed_consent.dog_id IS 'The dog. Held here so the database can refuse a form whose subject number and ownership are for different dogs.';
COMMENT ON COLUMN signed_consent.dog_ownership_id IS 'The ownership the form was signed under. The form covers only samples taken in that ownership.';
COMMENT ON COLUMN signed_consent.owner_number_id IS 'Owner number written on the form.';
COMMENT ON COLUMN signed_consent.consent_form_version_id IS 'Version of the form.';
COMMENT ON COLUMN signed_consent.consent_signing_reason_id IS 'Why the form was signed.';
COMMENT ON COLUMN signed_consent.signed_on IS 'Day the owner signed. The form covers samples from this day on.';
COMMENT ON COLUMN signed_consent.allows_genetic_testing IS 'Owner ticked genetic testing. Empty on form 1.2, which forbids it.';
COMMENT ON COLUMN signed_consent.allows_other_laboratories IS 'Owner ticked sending samples to laboratories other than Encanto and Palo Cristi. Empty on form 1.2, which forbids it.';
COMMENT ON COLUMN signed_consent.allows_keeping_after_study IS 'Owner ticked keeping samples after the study ends. Empty on form 1.2, which says nothing about it.';
COMMENT ON COLUMN signed_consent.covers_earlier_samples IS 'Owner ticked that the form also covers samples already taken while they owned the dog. Empty on form 1.2, which does not offer it.';
COMMENT ON COLUMN signed_consent.has_tick_boxes IS 'Worked out from the ticks. Lets the database check that ticks are present on form 2.0 and absent on form 1.2.';

CREATE TABLE consent_withdrawal (
    consent_withdrawal_id  integer GENERATED ALWAYS AS IDENTITY,
    subject_id             text NOT NULL,
    dog_id                 integer NOT NULL,
    dog_ownership_id       integer NOT NULL,
    notice_received_on     date NOT NULL,
    entered_on             date NOT NULL,
    CONSTRAINT consent_withdrawal_pk PRIMARY KEY (consent_withdrawal_id),
    CONSTRAINT consent_withdrawal_ownership_uq UNIQUE (dog_ownership_id),
    CONSTRAINT consent_withdrawal_subject_fk FOREIGN KEY (subject_id, dog_id) REFERENCES subject (subject_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT consent_withdrawal_dog_ownership_fk FOREIGN KEY (dog_ownership_id, dog_id) REFERENCES dog_ownership (dog_ownership_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT consent_withdrawal_dates_ck CHECK (entered_on >= notice_received_on)
);
COMMENT ON TABLE  consent_withdrawal IS 'An owner''s notice to stop. It reaches every sample taken from the dog, under any subject number, while that person owned it.';
COMMENT ON COLUMN consent_withdrawal.consent_withdrawal_id IS 'Withdrawal number. Generated.';
COMMENT ON COLUMN consent_withdrawal.subject_id IS 'Subject number the notice was entered against.';
COMMENT ON COLUMN consent_withdrawal.dog_id IS 'The dog. Held here so the database can refuse a subject number and ownership that are for different dogs.';
COMMENT ON COLUMN consent_withdrawal.dog_ownership_id IS 'The ownership the notice ends consent for.';
COMMENT ON COLUMN consent_withdrawal.notice_received_on IS 'Day the clinic received the notice. The withdrawal counts from this day.';
COMMENT ON COLUMN consent_withdrawal.entered_on IS 'Day Encanto put it in the tracker. Often later than the notice.';


-- ############################################################################
-- 4. DRAWS AND SEROLOGY
-- ############################################################################

CREATE TABLE draw (
    draw_id     text NOT NULL,
    subject_id  text NOT NULL,
    visit_id    text NOT NULL,
    drawn_at    timestamptz NOT NULL,
    arrived_at  timestamptz NOT NULL,
    frozen_at   timestamptz NOT NULL,
    carrier_id  integer NOT NULL,
    CONSTRAINT draw_pk PRIMARY KEY (draw_id),
    CONSTRAINT draw_subject_visit_uq UNIQUE (subject_id, visit_id),
    CONSTRAINT draw_subject_fk FOREIGN KEY (subject_id) REFERENCES subject (subject_id),
    CONSTRAINT draw_visit_fk FOREIGN KEY (visit_id) REFERENCES visit (visit_id),
    CONSTRAINT draw_carrier_fk FOREIGN KEY (carrier_id) REFERENCES carrier (carrier_id),
    CONSTRAINT draw_id_ck CHECK (draw_id ~ '^DR-[0-9]{5}$'),
    CONSTRAINT draw_times_ck CHECK (drawn_at < arrived_at AND arrived_at <= frozen_at)
);
COMMENT ON TABLE  draw IS 'One visit by one dog to one clinic, with the tubes taken that day.';
COMMENT ON COLUMN draw.draw_id IS 'Draw number. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN draw.subject_id IS 'Subject number the draw was taken under.';
COMMENT ON COLUMN draw.visit_id IS 'Which planned visit it was.';
COMMENT ON COLUMN draw.drawn_at IS 'Moment of the draw. Entered by the clinic''s own clock and stored as a true moment, so it can be compared with Phoenix times.';
COMMENT ON COLUMN draw.arrived_at IS 'Moment the carrier handed the tubes over at Encanto. Phoenix clock.';
COMMENT ON COLUMN draw.frozen_at IS 'Moment the vials went into a freezer. Phoenix clock.';
COMMENT ON COLUMN draw.carrier_id IS 'Who brought the tubes.';

CREATE TABLE serology_report (
    serology_report_id           text NOT NULL,
    draw_id                      text NOT NULL,
    serology_test_id             text NOT NULL,
    serology_outcome_id          integer NOT NULL,
    reported_on                  date NOT NULL,
    replaced_serology_report_id  text,
    CONSTRAINT serology_report_pk PRIMARY KEY (serology_report_id),
    CONSTRAINT serology_report_same_test_uq UNIQUE (serology_report_id, draw_id, serology_test_id),
    CONSTRAINT serology_report_replaced_uq UNIQUE (replaced_serology_report_id),
    CONSTRAINT serology_report_draw_fk FOREIGN KEY (draw_id) REFERENCES draw (draw_id),
    CONSTRAINT serology_report_outcome_fk FOREIGN KEY (serology_outcome_id, serology_test_id) REFERENCES serology_outcome (serology_outcome_id, serology_test_id),
    CONSTRAINT serology_report_replaced_fk FOREIGN KEY (replaced_serology_report_id, draw_id, serology_test_id) REFERENCES serology_report (serology_report_id, draw_id, serology_test_id),
    CONSTRAINT serology_report_id_ck CHECK (serology_report_id ~ '^R-[0-9]{5}$'),
    CONSTRAINT serology_report_replaced_ck CHECK (replaced_serology_report_id <> serology_report_id)
);
COMMENT ON TABLE  serology_report IS 'Antibody results. A correction is a new report that points to the one it replaces; both are kept.';
COMMENT ON COLUMN serology_report.serology_report_id IS 'Report number. Comes from outside (the laboratory).';
COMMENT ON COLUMN serology_report.draw_id IS 'The draw that was tested.';
COMMENT ON COLUMN serology_report.serology_test_id IS 'Which test.';
COMMENT ON COLUMN serology_report.serology_outcome_id IS 'The result.';
COMMENT ON COLUMN serology_report.reported_on IS 'Day the result was reported.';
COMMENT ON COLUMN serology_report.replaced_serology_report_id IS 'The earlier report this one corrects. Must be for the same draw and test. Empty on an original report.';


-- ############################################################################
-- 5. VIALS, POOLS AND THAWS
-- ############################################################################

CREATE TABLE shipment (
    shipment_id          text NOT NULL,
    shipped_on           date NOT NULL,
    laboratory_id        integer NOT NULL,
    shipment_purpose_id  text NOT NULL,
    CONSTRAINT shipment_pk PRIMARY KEY (shipment_id),
    CONSTRAINT shipment_shipped_on_uq UNIQUE (shipment_id, shipped_on),
    CONSTRAINT shipment_laboratory_fk FOREIGN KEY (laboratory_id) REFERENCES laboratory (laboratory_id),
    CONSTRAINT shipment_purpose_fk FOREIGN KEY (shipment_purpose_id) REFERENCES shipment_purpose (shipment_purpose_id),
    CONSTRAINT shipment_id_ck CHECK (shipment_id ~ '^SH-[0-9]{2}-[0-9]{3}$')
);
COMMENT ON TABLE  shipment IS 'A parcel of vials sent on one day to one place for one purpose.';
COMMENT ON COLUMN shipment.shipment_id IS 'Shipment number. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN shipment.shipped_on IS 'Day it left Encanto.';
COMMENT ON COLUMN shipment.laboratory_id IS 'Where it went.';
COMMENT ON COLUMN shipment.shipment_purpose_id IS 'What it was for.';

CREATE TABLE pool (
    pool_id                   text NOT NULL,
    mixed_at                  timestamptz NOT NULL,
    mixed_by_staff_member_id  integer NOT NULL,
    CONSTRAINT pool_pk PRIMARY KEY (pool_id),
    CONSTRAINT pool_mixed_at_uq UNIQUE (pool_id, mixed_at),
    CONSTRAINT pool_staff_member_fk FOREIGN KEY (mixed_by_staff_member_id) REFERENCES staff_member (staff_member_id),
    CONSTRAINT pool_id_ck CHECK (pool_id ~ '^PL-[0-9]{2,}$')
);
COMMENT ON TABLE  pool IS 'A control serum mixed from several vials.';
COMMENT ON COLUMN pool.pool_id IS 'Pool number, never reused. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN pool.mixed_at IS 'Moment it was mixed. Phoenix clock.';
COMMENT ON COLUMN pool.mixed_by_staff_member_id IS 'Who mixed it.';

CREATE TABLE vial (
    vial_id               integer GENERATED ALWAYS AS IDENTITY,
    label                 text NOT NULL,
    sample_type_id        text NOT NULL,
    draw_id               text,
    source_vial_id        integer,
    pool_id               text,
    made_at               timestamptz NOT NULL,
    filled_volume_ul      integer NOT NULL,
    source_volume_ul      integer,
    vial_condition_id     text,
    departure_type_id     text,
    left_on               date,
    shipment_id           text,
    shipment_line_number  integer,
    shipped_volume_ul     integer,
    CONSTRAINT vial_pk PRIMARY KEY (vial_id),
    CONSTRAINT vial_pool_uq UNIQUE (pool_id),
    CONSTRAINT vial_sample_type_uq UNIQUE (vial_id, sample_type_id),
    CONSTRAINT vial_shipment_line_uq UNIQUE (shipment_id, shipment_line_number),
    CONSTRAINT vial_sample_type_fk FOREIGN KEY (sample_type_id) REFERENCES sample_type (sample_type_id),
    CONSTRAINT vial_draw_fk FOREIGN KEY (draw_id) REFERENCES draw (draw_id),
    CONSTRAINT vial_source_vial_fk FOREIGN KEY (source_vial_id) REFERENCES vial (vial_id),
    CONSTRAINT vial_pool_fk FOREIGN KEY (pool_id, made_at) REFERENCES pool (pool_id, mixed_at),
    CONSTRAINT vial_vial_condition_fk FOREIGN KEY (vial_condition_id) REFERENCES vial_condition (vial_condition_id),
    CONSTRAINT vial_departure_type_fk FOREIGN KEY (departure_type_id) REFERENCES departure_type (departure_type_id),
    CONSTRAINT vial_shipment_fk FOREIGN KEY (shipment_id, left_on) REFERENCES shipment (shipment_id, shipped_on),
    CONSTRAINT vial_label_ck CHECK (label ~ '^HV[0-9]{6}$'),
    CONSTRAINT vial_one_origin_ck CHECK (num_nonnulls(draw_id, source_vial_id, pool_id) = 1),
    CONSTRAINT vial_origin_type_ck CHECK (
           (sample_type_id = 'POOL' AND pool_id IS NOT NULL)
        OR (sample_type_id = 'EDT'  AND draw_id IS NOT NULL)
        OR (sample_type_id = 'DNA'  AND source_vial_id IS NOT NULL)
        OR (sample_type_id = 'SER'  AND pool_id IS NULL)),
    CONSTRAINT vial_filled_volume_ck CHECK (filled_volume_ul > 0),
    CONSTRAINT vial_source_volume_ck CHECK (source_volume_ul IS NULL OR (source_volume_ul > 0 AND source_vial_id IS NOT NULL)),
    CONSTRAINT vial_departure_ck CHECK (num_nonnulls(departure_type_id, left_on) IN (0, 2)),
    CONSTRAINT vial_left_after_made_ck CHECK (left_on >= (made_at AT TIME ZONE 'America/Phoenix')::date),
    CONSTRAINT vial_mixing_tube_ck CHECK (sample_type_id <> 'POOL' OR left_on IS NULL OR left_on = (made_at AT TIME ZONE 'America/Phoenix')::date),
    CONSTRAINT vial_shipped_ck CHECK (num_nonnulls(shipment_id, shipment_line_number, shipped_volume_ul) = CASE WHEN departure_type_id = 'S' THEN 3 ELSE 0 END),
    CONSTRAINT vial_shipped_volume_ck CHECK (shipped_volume_ul > 0 AND shipped_volume_ul <= filled_volume_ul),
    CONSTRAINT vial_label_rest_ex EXCLUDE USING gist (
        label WITH =,
        daterange((made_at AT TIME ZONE 'America/Phoenix')::date, left_on + 21) WITH &&)
);
COMMENT ON TABLE  vial IS 'One physical tube. Each tube has its own row for good, even when its label number is later put on another tube.';
COMMENT ON COLUMN vial.vial_id IS 'Permanent number of the tube in this database, never reused. Generated.';
COMMENT ON COLUMN vial.label IS 'HV number printed on the tube. Can be used again 21 days after the earlier tube left (SOP-014, 2.2), so it does not identify a tube on its own.';
COMMENT ON COLUMN vial.sample_type_id IS 'What is in the tube.';
COMMENT ON COLUMN vial.draw_id IS 'The draw, for vials filled at receiving. Empty for all others.';
COMMENT ON COLUMN vial.source_vial_id IS 'The tube this one was filled or extracted from. For serum from a pool this is the mixing tube. Empty for vials filled at receiving.';
COMMENT ON COLUMN vial.pool_id IS 'Filled only on a mixing tube: the pool mixed in it.';
COMMENT ON COLUMN vial.made_at IS 'Moment the vial was filled; for vials filled at receiving, the moment frozen; for a mixing tube, the moment mixed. Phoenix clock.';
COMMENT ON COLUMN vial.filled_volume_ul IS 'Microliters put in the tube when it was made.';
COMMENT ON COLUMN vial.source_volume_ul IS 'Microliters taken out of the source tube to make this one (bench sheet, SOP-014 5.1). Empty for vials filled at receiving and where it was not recorded.';
COMMENT ON COLUMN vial.vial_condition_id IS 'Remark about the vial, if any.';
COMMENT ON COLUMN vial.departure_type_id IS 'How the vial left stock. Empty while it is on hand.';
COMMENT ON COLUMN vial.left_on IS 'Day the vial left stock. Empty while it is on hand.';
COMMENT ON COLUMN vial.shipment_id IS 'Shipment the vial left in. Filled for shipped vials only.';
COMMENT ON COLUMN vial.shipment_line_number IS 'Line number of the vial on the shipment list.';
COMMENT ON COLUMN vial.shipped_volume_ul IS 'Microliters in the vial when it shipped, as written on the shipment list.';

CREATE TABLE pool_ingredient (
    pool_ingredient_id  integer GENERATED ALWAYS AS IDENTITY,
    pool_id             text NOT NULL,
    vial_id             integer NOT NULL,
    volume_ul           integer NOT NULL,
    CONSTRAINT pool_ingredient_pk PRIMARY KEY (pool_ingredient_id),
    CONSTRAINT pool_ingredient_pool_vial_uq UNIQUE (pool_id, vial_id),
    CONSTRAINT pool_ingredient_pool_fk FOREIGN KEY (pool_id) REFERENCES pool (pool_id),
    CONSTRAINT pool_ingredient_vial_fk FOREIGN KEY (vial_id) REFERENCES vial (vial_id),
    CONSTRAINT pool_ingredient_volume_ck CHECK (volume_ul > 0)
);
COMMENT ON TABLE  pool_ingredient IS 'Each vial that went into a pool and how much was taken from it. The vial may itself hold serum from an earlier pool.';
COMMENT ON COLUMN pool_ingredient.pool_ingredient_id IS 'Ingredient number. Generated.';
COMMENT ON COLUMN pool_ingredient.pool_id IS 'The pool.';
COMMENT ON COLUMN pool_ingredient.vial_id IS 'The vial that went in.';
COMMENT ON COLUMN pool_ingredient.volume_ul IS 'Microliters taken from the vial.';

CREATE TABLE thaw (
    thaw_id           integer GENERATED ALWAYS AS IDENTITY,
    log_entry_number  integer,
    vial_id           integer NOT NULL,
    thawed_at         timestamptz NOT NULL,
    thaw_reason_id    text NOT NULL,
    pool_id           text,
    staff_member_id   integer NOT NULL,
    CONSTRAINT thaw_pk PRIMARY KEY (thaw_id),
    CONSTRAINT thaw_log_entry_number_uq UNIQUE (log_entry_number),
    CONSTRAINT thaw_vial_moment_uq UNIQUE (vial_id, thawed_at),
    CONSTRAINT thaw_vial_fk FOREIGN KEY (vial_id) REFERENCES vial (vial_id),
    CONSTRAINT thaw_thaw_reason_fk FOREIGN KEY (thaw_reason_id) REFERENCES thaw_reason (thaw_reason_id),
    CONSTRAINT thaw_pool_fk FOREIGN KEY (pool_id) REFERENCES pool (pool_id),
    CONSTRAINT thaw_staff_member_fk FOREIGN KEY (staff_member_id) REFERENCES staff_member (staff_member_id),
    CONSTRAINT thaw_pool_reason_ck CHECK ((thaw_reason_id = 'POOL') = (pool_id IS NOT NULL))
);
COMMENT ON TABLE  thaw IS 'Each time a vial was brought out and thawed on the bench. Freezer failures are not written here; they are worked out from freezer_reading.';
COMMENT ON COLUMN thaw.thaw_id IS 'Thaw number. Generated.';
COMMENT ON COLUMN thaw.log_entry_number IS 'Entry number in the old thaw log. Empty for thaws entered straight into this database.';
COMMENT ON COLUMN thaw.vial_id IS 'The vial that was thawed.';
COMMENT ON COLUMN thaw.thawed_at IS 'Moment of the thaw. Phoenix clock.';
COMMENT ON COLUMN thaw.thaw_reason_id IS 'Why it was thawed.';
COMMENT ON COLUMN thaw.pool_id IS 'The pool it was thawed for, when that was the reason.';
COMMENT ON COLUMN thaw.staff_member_id IS 'Who thawed it.';


-- ############################################################################
-- 6. FREEZERS, BOXES AND WHERE THINGS HAVE BEEN
-- ############################################################################

CREATE TABLE freezer (
    freezer_id         text NOT NULL,
    set_temperature_c  numeric(4,1) NOT NULL,
    CONSTRAINT freezer_pk PRIMARY KEY (freezer_id),
    CONSTRAINT freezer_id_ck CHECK (freezer_id ~ '^F-[0-9]{2}$')
);
COMMENT ON TABLE  freezer IS 'The freezers.';
COMMENT ON COLUMN freezer.freezer_id IS 'Number on the freezer door. Comes from outside.';
COMMENT ON COLUMN freezer.set_temperature_c IS 'Temperature it is set to hold, in degrees Celsius.';

CREATE TABLE freezer_reading (
    freezer_reading_id  bigint GENERATED ALWAYS AS IDENTITY,
    freezer_id          text NOT NULL,
    read_at             timestamptz NOT NULL,
    temperature_c       numeric(4,1) NOT NULL,
    reading_mode_id     text NOT NULL,
    CONSTRAINT freezer_reading_pk PRIMARY KEY (freezer_reading_id),
    CONSTRAINT freezer_reading_moment_uq UNIQUE (freezer_id, read_at),
    CONSTRAINT freezer_reading_freezer_fk FOREIGN KEY (freezer_id) REFERENCES freezer (freezer_id),
    CONSTRAINT freezer_reading_mode_fk FOREIGN KEY (reading_mode_id) REFERENCES reading_mode (reading_mode_id),
    CONSTRAINT freezer_reading_temperature_ck CHECK (temperature_c BETWEEN -120 AND 60)
);
COMMENT ON TABLE  freezer_reading IS 'Every temperature saved by the freezer monitor.';
COMMENT ON COLUMN freezer_reading.freezer_reading_id IS 'Reading number. Generated.';
COMMENT ON COLUMN freezer_reading.freezer_id IS 'Freezer the probe is in.';
COMMENT ON COLUMN freezer_reading.read_at IS 'Moment of the reading. The monitor file is in UTC, seven hours ahead of Phoenix.';
COMMENT ON COLUMN freezer_reading.temperature_c IS 'Probe temperature in degrees Celsius.';
COMMENT ON COLUMN freezer_reading.reading_mode_id IS 'Routine or alarm.';

CREATE TABLE box (
    box_id          text NOT NULL,
    sample_type_id  text NOT NULL,
    opened_on       date NOT NULL,
    CONSTRAINT box_pk PRIMARY KEY (box_id),
    CONSTRAINT box_sample_type_uq UNIQUE (box_id, sample_type_id),
    CONSTRAINT box_sample_type_fk FOREIGN KEY (sample_type_id) REFERENCES sample_type (sample_type_id),
    CONSTRAINT box_id_ck CHECK (box_id ~ '^BX-[0-9]{3,}$'),
    CONSTRAINT box_no_mixing_tubes_ck CHECK (sample_type_id <> 'POOL')
);
COMMENT ON TABLE  box IS 'A storage box of 81 positions, 9 by 9, for one sample type.';
COMMENT ON COLUMN box.box_id IS 'Box number, never reused. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN box.sample_type_id IS 'The only sample type the box may hold.';
COMMENT ON COLUMN box.opened_on IS 'Day the box was started.';

CREATE TABLE box_placement (
    box_placement_id       integer GENERATED ALWAYS AS IDENTITY,
    box_id                 text NOT NULL,
    freezer_id             text NOT NULL,
    placed_at              timestamptz NOT NULL,
    removed_at             timestamptz,
    log_entry_number       integer,
    move_reason_id         text,
    moved_by_staff_member_id  integer,
    CONSTRAINT box_placement_pk PRIMARY KEY (box_placement_id),
    CONSTRAINT box_placement_log_entry_number_uq UNIQUE (log_entry_number),
    CONSTRAINT box_placement_box_fk FOREIGN KEY (box_id) REFERENCES box (box_id),
    CONSTRAINT box_placement_freezer_fk FOREIGN KEY (freezer_id) REFERENCES freezer (freezer_id),
    CONSTRAINT box_placement_move_reason_fk FOREIGN KEY (move_reason_id) REFERENCES move_reason (move_reason_id),
    CONSTRAINT box_placement_staff_member_fk FOREIGN KEY (moved_by_staff_member_id) REFERENCES staff_member (staff_member_id),
    CONSTRAINT box_placement_times_ck CHECK (removed_at > placed_at),
    CONSTRAINT box_placement_move_ck CHECK (num_nonnulls(move_reason_id, moved_by_staff_member_id) IN (0, 2)),
    CONSTRAINT box_placement_one_place_ex EXCLUDE USING gist (box_id WITH =, tstzrange(placed_at, removed_at) WITH &&)
);
COMMENT ON TABLE  box_placement IS 'Which freezer a box was in, and from when to when. A move closes one row and opens the next.';
COMMENT ON COLUMN box_placement.box_placement_id IS 'Placement number. Generated.';
COMMENT ON COLUMN box_placement.box_id IS 'The box.';
COMMENT ON COLUMN box_placement.freezer_id IS 'The freezer it stood in.';
COMMENT ON COLUMN box_placement.placed_at IS 'Moment it went in. Phoenix clock. For the first freezer, the start of the day the box was opened.';
COMMENT ON COLUMN box_placement.removed_at IS 'Moment it came out. Empty while it is still there.';
COMMENT ON COLUMN box_placement.log_entry_number IS 'Entry number in the old moves log for the move that brought it here. Empty for the first freezer and for new moves.';
COMMENT ON COLUMN box_placement.move_reason_id IS 'Why it was moved here. Empty for the first freezer.';
COMMENT ON COLUMN box_placement.moved_by_staff_member_id IS 'Who moved it here. Empty for the first freezer.';

CREATE TABLE vial_placement (
    vial_placement_id      integer GENERATED ALWAYS AS IDENTITY,
    vial_id                integer NOT NULL,
    box_id                 text NOT NULL,
    sample_type_id         text NOT NULL,
    box_position           text NOT NULL,
    placed_at              timestamptz NOT NULL,
    removed_at             timestamptz,
    log_entry_number       integer,
    move_reason_id         text,
    moved_by_staff_member_id  integer,
    CONSTRAINT vial_placement_pk PRIMARY KEY (vial_placement_id),
    CONSTRAINT vial_placement_log_entry_number_uq UNIQUE (log_entry_number),
    CONSTRAINT vial_placement_vial_fk FOREIGN KEY (vial_id, sample_type_id) REFERENCES vial (vial_id, sample_type_id),
    CONSTRAINT vial_placement_box_fk FOREIGN KEY (box_id, sample_type_id) REFERENCES box (box_id, sample_type_id),
    CONSTRAINT vial_placement_move_reason_fk FOREIGN KEY (move_reason_id) REFERENCES move_reason (move_reason_id),
    CONSTRAINT vial_placement_staff_member_fk FOREIGN KEY (moved_by_staff_member_id) REFERENCES staff_member (staff_member_id),
    CONSTRAINT vial_placement_position_ck CHECK (box_position ~ '^[A-I][1-9]$'),
    CONSTRAINT vial_placement_times_ck CHECK (removed_at > placed_at),
    CONSTRAINT vial_placement_move_ck CHECK (num_nonnulls(move_reason_id, moved_by_staff_member_id) IN (0, 2)),
    CONSTRAINT vial_placement_one_place_ex EXCLUDE USING gist (vial_id WITH =, tstzrange(placed_at, removed_at) WITH &&),
    CONSTRAINT vial_placement_one_vial_ex EXCLUDE USING gist (box_id WITH =, box_position WITH =, tstzrange(placed_at, removed_at) WITH &&)
);
COMMENT ON TABLE  vial_placement IS 'Which box and position a vial was in, and from when to when. The freezer follows from box_placement.';
COMMENT ON COLUMN vial_placement.vial_placement_id IS 'Placement number. Generated.';
COMMENT ON COLUMN vial_placement.vial_id IS 'The vial.';
COMMENT ON COLUMN vial_placement.box_id IS 'The box.';
COMMENT ON COLUMN vial_placement.sample_type_id IS 'Sample type of both the vial and the box. Held here so the database can refuse a vial in the wrong kind of box.';
COMMENT ON COLUMN vial_placement.box_position IS 'Position in the 9 by 9 grid: row letter, column number.';
COMMENT ON COLUMN vial_placement.placed_at IS 'Moment it went in. Phoenix clock. For the first position, the moment the vial was made.';
COMMENT ON COLUMN vial_placement.removed_at IS 'Moment it came out, by a move or because the vial left. Empty while it is still there.';
COMMENT ON COLUMN vial_placement.log_entry_number IS 'Entry number in the old moves log for the move that brought it here. Empty for the first position and for new moves.';
COMMENT ON COLUMN vial_placement.move_reason_id IS 'Why it was moved here. Empty for the first position.';
COMMENT ON COLUMN vial_placement.moved_by_staff_member_id IS 'Who moved it here. Empty for the first position.';


-- ############################################################################
-- 7. INDEXES (foreign keys and common searches not already covered by a key)
-- ############################################################################

CREATE INDEX subject_dog_ix                ON subject (dog_id);
CREATE INDEX owner_number_owner_ix         ON owner_number (owner_id);
CREATE INDEX owner_mobile_phone_number_ix  ON owner (mobile_phone_number);
CREATE INDEX dog_ownership_owner_ix        ON dog_ownership (owner_id);
CREATE INDEX signed_consent_subject_ix     ON signed_consent (subject_id);
CREATE INDEX signed_consent_ownership_ix   ON signed_consent (dog_ownership_id, signed_on);
CREATE INDEX consent_withdrawal_subject_ix ON consent_withdrawal (subject_id);
CREATE INDEX serology_report_draw_ix       ON serology_report (draw_id, serology_test_id);
CREATE UNIQUE INDEX serology_report_one_original_ix ON serology_report (draw_id, serology_test_id) WHERE replaced_serology_report_id IS NULL;
CREATE INDEX vial_label_ix                 ON vial (label, made_at);
CREATE INDEX vial_draw_ix                  ON vial (draw_id);
CREATE INDEX vial_source_vial_ix           ON vial (source_vial_id);
CREATE INDEX vial_on_hand_ix               ON vial (sample_type_id) WHERE left_on IS NULL;
CREATE INDEX pool_ingredient_vial_ix       ON pool_ingredient (vial_id);
CREATE INDEX thaw_pool_ix                  ON thaw (pool_id);
CREATE INDEX box_placement_freezer_ix      ON box_placement (freezer_id, placed_at);
CREATE INDEX vial_placement_vial_ix        ON vial_placement (vial_id, placed_at);
CREATE INDEX vial_placement_box_ix         ON vial_placement (box_id, box_position, placed_at);
CREATE INDEX freezer_reading_warm_ix       ON freezer_reading (freezer_id, read_at) WHERE temperature_c > -40;
COMMENT ON INDEX serology_report_one_original_ix IS 'One original report for each draw and test. With serology_report_replaced_uq this leaves exactly one current result.';


-- ############################################################################
-- 8. TRIGGERS: rules that look at more than one row, which a constraint cannot
-- ############################################################################

CREATE FUNCTION close_of_day (day date) RETURNS timestamptz
LANGUAGE sql IMMUTABLE PARALLEL SAFE
RETURN (day + 1)::timestamp AT TIME ZONE 'America/Phoenix';
COMMENT ON FUNCTION close_of_day (date) IS 'The moment a Phoenix business day is over: midnight at its end.';

CREATE FUNCTION vial_volume_left_ul (which_vial_id integer, as_of timestamptz) RETURNS integer
LANGUAGE sql STABLE
RETURN (
    SELECT (v.filled_volume_ul
            - coalesce((SELECT sum(c.source_volume_ul) FROM vf2402.vial c WHERE c.source_vial_id = v.vial_id AND c.made_at <= as_of), 0)
            - coalesce((SELECT sum(i.volume_ul) FROM vf2402.pool_ingredient i JOIN vf2402.pool p USING (pool_id)
                        WHERE i.vial_id = v.vial_id AND p.mixed_at <= as_of), 0))::integer
    FROM vf2402.vial v WHERE v.vial_id = which_vial_id);
COMMENT ON FUNCTION vial_volume_left_ul (integer, timestamptz) IS 'Microliters that should be left in a vial at a moment: filled, less what was taken to fill other vials, extract DNA or mix pools. Does not look at whether the vial has left.';

CREATE FUNCTION check_vial_source () RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    source  vf2402.vial%ROWTYPE;
BEGIN
    IF NEW.source_vial_id IS NULL THEN
        RETURN NEW;
    END IF;
    -- lock the source so two people cannot take the same microliters
    SELECT * INTO source FROM vf2402.vial WHERE vial_id = NEW.source_vial_id FOR UPDATE;
    IF NOT FOUND THEN
        RETURN NEW;  -- the foreign key reports this
    END IF;
    IF NOT ((NEW.sample_type_id = 'DNA' AND source.sample_type_id = 'EDT')
         OR (NEW.sample_type_id = 'SER' AND source.sample_type_id IN ('SER', 'POOL'))) THEN
        RAISE EXCEPTION 'A % vial cannot be made from a % vial (%)', NEW.sample_type_id, source.sample_type_id, source.label
            USING ERRCODE = 'check_violation', CONSTRAINT = 'vial_source_tr';
    END IF;
    IF NEW.made_at < source.made_at OR (NEW.made_at AT TIME ZONE 'America/Phoenix')::date > source.left_on THEN
        RAISE EXCEPTION 'Vial % was not in stock when % was filled from it', source.label, NEW.label
            USING ERRCODE = 'check_violation', CONSTRAINT = 'vial_source_tr';
    END IF;
    IF NEW.source_volume_ul > vf2402.vial_volume_left_ul(source.vial_id, 'infinity')
                              + (CASE WHEN TG_OP = 'UPDATE' AND OLD.source_vial_id = NEW.source_vial_id THEN coalesce(OLD.source_volume_ul, 0) ELSE 0 END) THEN
        RAISE EXCEPTION 'Vial % does not hold % microliters', source.label, NEW.source_volume_ul
            USING ERRCODE = 'check_violation', CONSTRAINT = 'vial_source_tr';
    END IF;
    RETURN NEW;
END $$;
COMMENT ON FUNCTION check_vial_source () IS 'Refuses a vial made from the wrong type of vial, from one not in stock at the time, or with more than was left in it.';
CREATE TRIGGER vial_source_tr BEFORE INSERT OR UPDATE OF source_vial_id, source_volume_ul, sample_type_id, made_at ON vial
    FOR EACH ROW EXECUTE FUNCTION check_vial_source ();

CREATE FUNCTION check_pool_ingredient () RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    ingredient  vf2402.vial%ROWTYPE;
    mixed       timestamptz;
BEGIN
    SELECT * INTO ingredient FROM vf2402.vial WHERE vial_id = NEW.vial_id FOR UPDATE;
    SELECT mixed_at INTO mixed FROM vf2402.pool WHERE pool_id = NEW.pool_id;
    IF ingredient.vial_id IS NULL OR mixed IS NULL THEN
        RETURN NEW;  -- the foreign keys report this
    END IF;
    IF ingredient.sample_type_id <> 'SER' THEN
        RAISE EXCEPTION 'Only serum goes into a pool; vial % is %', ingredient.label, ingredient.sample_type_id
            USING ERRCODE = 'check_violation', CONSTRAINT = 'pool_ingredient_tr';
    END IF;
    IF ingredient.made_at >= mixed OR (mixed AT TIME ZONE 'America/Phoenix')::date > ingredient.left_on THEN
        RAISE EXCEPTION 'Vial % was not in stock when pool % was mixed', ingredient.label, NEW.pool_id
            USING ERRCODE = 'check_violation', CONSTRAINT = 'pool_ingredient_tr';
    END IF;
    IF NEW.volume_ul > vf2402.vial_volume_left_ul(NEW.vial_id, 'infinity')
                       + (CASE WHEN TG_OP = 'UPDATE' AND OLD.vial_id = NEW.vial_id THEN OLD.volume_ul ELSE 0 END) THEN
        RAISE EXCEPTION 'Vial % does not hold % microliters', ingredient.label, NEW.volume_ul
            USING ERRCODE = 'check_violation', CONSTRAINT = 'pool_ingredient_tr';
    END IF;
    RETURN NEW;
END $$;
COMMENT ON FUNCTION check_pool_ingredient () IS 'Refuses a pool ingredient that is not serum, was not in stock when the pool was mixed, or is more than was left in the vial. Also keeps a pool from containing itself.';
CREATE TRIGGER pool_ingredient_tr BEFORE INSERT OR UPDATE ON pool_ingredient
    FOR EACH ROW EXECUTE FUNCTION check_pool_ingredient ();

CREATE FUNCTION check_thaw () RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    thawed  vf2402.vial%ROWTYPE;
BEGIN
    SELECT * INTO thawed FROM vf2402.vial WHERE vial_id = NEW.vial_id;
    IF thawed.sample_type_id = 'POOL' THEN
        RAISE EXCEPTION 'Mixing tube % is never frozen, so it cannot be thawed', thawed.label
            USING ERRCODE = 'check_violation', CONSTRAINT = 'thaw_tr';
    END IF;
    IF NEW.thawed_at < thawed.made_at OR (NEW.thawed_at AT TIME ZONE 'America/Phoenix')::date > thawed.left_on THEN
        RAISE EXCEPTION 'Vial % was not in stock at the time of the thaw', thawed.label
            USING ERRCODE = 'check_violation', CONSTRAINT = 'thaw_tr';
    END IF;
    RETURN NEW;
END $$;
COMMENT ON FUNCTION check_thaw () IS 'Refuses a thaw dated before the vial was made or after it left, which is how a reused label gets a thaw that belongs to another tube.';
CREATE TRIGGER thaw_tr BEFORE INSERT OR UPDATE OF vial_id, thawed_at ON thaw
    FOR EACH ROW EXECUTE FUNCTION check_thaw ();

CREATE FUNCTION check_vial_placement () RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    stored  vf2402.vial%ROWTYPE;
BEGIN
    SELECT * INTO stored FROM vf2402.vial WHERE vial_id = NEW.vial_id;
    IF NEW.placed_at < stored.made_at
       OR coalesce(NEW.removed_at, 'infinity') > vf2402.close_of_day(stored.left_on) THEN
        RAISE EXCEPTION 'Vial % was not in stock for all of this placement', stored.label
            USING ERRCODE = 'check_violation', CONSTRAINT = 'vial_placement_tr';
    END IF;
    RETURN NEW;
END $$;
COMMENT ON FUNCTION check_vial_placement () IS 'Refuses a storage position dated before the vial was made or after it left.';
CREATE TRIGGER vial_placement_tr BEFORE INSERT OR UPDATE OF vial_id, placed_at, removed_at ON vial_placement
    FOR EACH ROW EXECUTE FUNCTION check_vial_placement ();

CREATE FUNCTION free_position_of_departed_vial () RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE vf2402.vial_placement
       SET removed_at = greatest(placed_at + interval '1 minute', least(now(), vf2402.close_of_day(NEW.left_on)))
     WHERE vial_id = NEW.vial_id AND removed_at IS NULL;
    RETURN NULL;
END $$;
COMMENT ON FUNCTION free_position_of_departed_vial () IS 'When a vial is marked shipped, used up or destroyed, closes its storage position so the position can be refilled.';
CREATE TRIGGER vial_departure_tr AFTER UPDATE OF left_on ON vial
    FOR EACH ROW WHEN (OLD.left_on IS NULL AND NEW.left_on IS NOT NULL) EXECUTE FUNCTION free_position_of_departed_vial ();

CREATE FUNCTION check_signed_consent () RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    ownership  vf2402.dog_ownership%ROWTYPE;
BEGIN
    SELECT * INTO ownership FROM vf2402.dog_ownership WHERE dog_ownership_id = NEW.dog_ownership_id;
    IF NEW.signed_on < ownership.owned_from OR NEW.signed_on >= ownership.owned_until THEN
        RAISE EXCEPTION 'Consent for % was signed on a day this person did not own the dog', NEW.subject_id
            USING ERRCODE = 'check_violation', CONSTRAINT = 'signed_consent_tr';
    END IF;
    IF (SELECT owner_id FROM vf2402.owner_number WHERE owner_number_id = NEW.owner_number_id) <> ownership.owner_id THEN
        RAISE EXCEPTION 'Owner number % is not the owner in this ownership', NEW.owner_number_id
            USING ERRCODE = 'check_violation', CONSTRAINT = 'signed_consent_tr';
    END IF;
    RETURN NEW;
END $$;
COMMENT ON FUNCTION check_signed_consent () IS 'Refuses a form signed by someone who did not own the dog that day.';
CREATE TRIGGER signed_consent_tr BEFORE INSERT OR UPDATE ON signed_consent
    FOR EACH ROW EXECUTE FUNCTION check_signed_consent ();


-- ############################################################################
-- 9. WORKED-OUT FACTS: thaws, consent, location. Nothing here is stored.
-- ############################################################################

CREATE VIEW draw_timing AS
SELECT d.draw_id, d.subject_id, d.visit_id,
       d.drawn_at AT TIME ZONE c.time_zone_id         AS drawn_at_clinic_clock,
       (d.drawn_at AT TIME ZONE c.time_zone_id)::date AS drawn_on,
       d.frozen_at AT TIME ZONE 'America/Phoenix'     AS frozen_at_phoenix_clock,
       extract(epoch FROM d.frozen_at - d.drawn_at) / 3600.0                        AS hours_to_freezer,
       d.frozen_at - d.drawn_at > interval '8 hours'  AS is_late
FROM draw d
JOIN subject s USING (subject_id)
JOIN clinic c USING (clinic_id);
COMMENT ON VIEW draw_timing IS 'How long each draw took to reach the freezer, with the clinic clock allowed for. Late means more than 8 hours (SOP-014, 1.5).';
COMMENT ON COLUMN draw_timing.draw_id IS 'Draw number.';
COMMENT ON COLUMN draw_timing.subject_id IS 'Subject number.';
COMMENT ON COLUMN draw_timing.visit_id IS 'Visit.';
COMMENT ON COLUMN draw_timing.drawn_at_clinic_clock IS 'Date and time as written on the tube card.';
COMMENT ON COLUMN draw_timing.drawn_on IS 'Day of the draw at the clinic.';
COMMENT ON COLUMN draw_timing.frozen_at_phoenix_clock IS 'Date and time frozen, by the receiving room clock.';
COMMENT ON COLUMN draw_timing.hours_to_freezer IS 'True hours from draw to freezer, not rounded.';
COMMENT ON COLUMN draw_timing.is_late IS 'Yes if more than 8 hours.';

CREATE VIEW vial_share AS
WITH RECURSIVE pool_total AS (
    SELECT pool_id, sum(volume_ul) AS total_volume_ul FROM pool_ingredient GROUP BY pool_id
), step AS (
    -- a vial filled from another holds the same blend
    SELECT source_vial_id AS from_vial_id, vial_id AS to_vial_id, 1::numeric AS fraction, NULL::date AS mixed_on
    FROM vial WHERE source_vial_id IS NOT NULL
    UNION ALL
    -- a mixing tube holds each ingredient in proportion to its volume
    SELECT i.vial_id, tube.vial_id, i.volume_ul::numeric / t.total_volume_ul, (p.mixed_at AT TIME ZONE 'America/Phoenix')::date
    FROM pool_ingredient i
    JOIN pool p USING (pool_id)
    JOIN pool_total t USING (pool_id)
    JOIN vial tube ON tube.pool_id = i.pool_id
), walk (vial_id, draw_id, share, first_mixed_on) AS (
    SELECT vial_id, draw_id, 1::numeric, NULL::date FROM vial WHERE draw_id IS NOT NULL
    UNION ALL
    SELECT s.to_vial_id, w.draw_id, w.share * s.fraction, coalesce(w.first_mixed_on, s.mixed_on)
    FROM walk w JOIN step s ON s.from_vial_id = w.vial_id
)
SELECT vial_id, draw_id, sum(share) AS share, max(first_mixed_on) AS first_mixed_on
FROM walk
GROUP BY vial_id, draw_id;
COMMENT ON VIEW vial_share IS 'Which draws the contents of every vial come from, and in what share, followed back through fills, extractions and pools within pools.';
COMMENT ON COLUMN vial_share.vial_id IS 'The vial.';
COMMENT ON COLUMN vial_share.draw_id IS 'A draw that is in it.';
COMMENT ON COLUMN vial_share.share IS 'Part of the contents that came from this draw. 1 means all of it. Shares of a vial add up to 1.';
COMMENT ON COLUMN vial_share.first_mixed_on IS 'Day this sample was first mixed with other dogs. Empty if it never was.';

CREATE VIEW freezer_warm_spell AS
WITH reading AS (
    SELECT freezer_id, read_at, temperature_c,
           lead(read_at) OVER by_time                                    AS next_read_at,
           count(*) FILTER (WHERE temperature_c <= -40) OVER by_time     AS spell_group,
           count(*) FILTER (WHERE temperature_c <= -65) OVER by_time     AS event_group
    FROM freezer_reading
    WINDOW by_time AS (PARTITION BY freezer_id ORDER BY read_at)
), spell AS (
    SELECT freezer_id, event_group,
           min(read_at) AS spell_started_at,
           max(coalesce(next_read_at, read_at)) AS spell_ended_at,
           max(temperature_c) AS warmest_c
    FROM reading
    WHERE temperature_c > -40
    GROUP BY freezer_id, event_group, spell_group
)
SELECT freezer_id,
       min(spell_started_at) OVER (PARTITION BY freezer_id, event_group) AS event_started_at,
       spell_started_at, spell_ended_at, warmest_c
FROM spell;
COMMENT ON VIEW freezer_warm_spell IS 'Times when a freezer was warmer than -40 C, read from the monitor. A spell runs from the first warm reading to the next reading at -40 C or colder. Spells belong to one event until the freezer is back to -65 C, the alarm level.';
COMMENT ON COLUMN freezer_warm_spell.freezer_id IS 'The freezer.';
COMMENT ON COLUMN freezer_warm_spell.event_started_at IS 'Start of the event this spell belongs to.';
COMMENT ON COLUMN freezer_warm_spell.spell_started_at IS 'First reading warmer than -40 C.';
COMMENT ON COLUMN freezer_warm_spell.spell_ended_at IS 'Next reading at -40 C or colder.';
COMMENT ON COLUMN freezer_warm_spell.warmest_c IS 'Warmest reading in the spell, in degrees Celsius.';

CREATE VIEW vial_warm_exposure AS
SELECT vp.vial_id, w.freezer_id, w.event_started_at,
       sum(extract(epoch FROM least(w.spell_ended_at, vp.removed_at, bp.removed_at)
                            - greatest(w.spell_started_at, vp.placed_at, bp.placed_at))) / 60.0 AS warm_minutes,
       max(least(w.spell_ended_at, vp.removed_at, bp.removed_at)) AS exposure_ended_at
FROM freezer_warm_spell w
JOIN box_placement bp  ON bp.freezer_id = w.freezer_id
                      AND bp.placed_at < w.spell_ended_at AND coalesce(bp.removed_at, 'infinity') > w.spell_started_at
JOIN vial_placement vp ON vp.box_id = bp.box_id
                      AND vp.placed_at < least(w.spell_ended_at, bp.removed_at)
                      AND coalesce(vp.removed_at, 'infinity') > greatest(w.spell_started_at, bp.placed_at)
GROUP BY vp.vial_id, w.freezer_id, w.event_started_at;
COMMENT ON VIEW vial_warm_exposure IS 'For every freezer event, how many minutes each vial spent in the freezer while it was warmer than -40 C. Boxes moved out part way get only their own minutes.';
COMMENT ON COLUMN vial_warm_exposure.vial_id IS 'The vial.';
COMMENT ON COLUMN vial_warm_exposure.freezer_id IS 'The freezer.';
COMMENT ON COLUMN vial_warm_exposure.event_started_at IS 'Start of the event.';
COMMENT ON COLUMN vial_warm_exposure.warm_minutes IS 'Minutes the vial was in the freezer while it was too warm.';
COMMENT ON COLUMN vial_warm_exposure.exposure_ended_at IS 'When the vial came out or the freezer recovered.';

CREATE VIEW vial_thaw_event AS
SELECT vial_id, thawed_at AS counted_at, 'bench'::text AS thaw_kind, thaw_id, NULL::text AS freezer_id
FROM thaw
UNION ALL
SELECT vial_id, exposure_ended_at, 'freezer', NULL, freezer_id
FROM vial_warm_exposure
WHERE warm_minutes > 30;
COMMENT ON VIEW vial_thaw_event IS 'Everything that counts as a thaw under SOP-014: bench thaws (4.1) and more than 30 minutes in a freezer warmer than -40 C (4.5).';
COMMENT ON COLUMN vial_thaw_event.vial_id IS 'The vial.';
COMMENT ON COLUMN vial_thaw_event.counted_at IS 'When it counts from.';
COMMENT ON COLUMN vial_thaw_event.thaw_kind IS 'bench or freezer.';
COMMENT ON COLUMN vial_thaw_event.thaw_id IS 'The thaw record, for a bench thaw.';
COMMENT ON COLUMN vial_thaw_event.freezer_id IS 'The freezer, for a freezer event.';

CREATE FUNCTION vial_thaw_count_at (as_of date)
RETURNS TABLE (vial_id integer, thaw_count integer)
LANGUAGE sql STABLE AS $$
    WITH RECURSIVE event AS MATERIALIZED (
        SELECT e.vial_id, array_agg(e.counted_at) AS counted_at
        FROM vf2402.vial_thaw_event e GROUP BY e.vial_id
    ), walk (vial_id, at_vial_id, until, thaws) AS (
        -- the vial's own thaws
        SELECT v.vial_id, v.vial_id, vf2402.close_of_day(as_of),
               (SELECT count(*) FROM unnest(e.counted_at) t WHERE t < vf2402.close_of_day(as_of))
        FROM vf2402.vial v LEFT JOIN event e ON e.vial_id = v.vial_id
        WHERE v.made_at < vf2402.close_of_day(as_of)
        UNION ALL
        -- plus what each tube behind it had been through up to the moment it was used. DNA starts again at zero.
        SELECT w.vial_id, p.from_vial_id, p.used_at,
               w.thaws + (SELECT count(*) FROM unnest(e.counted_at) t WHERE t <= p.used_at)
        FROM walk w
        JOIN (SELECT c.vial_id, c.source_vial_id AS from_vial_id, c.made_at AS used_at
              FROM vf2402.vial c WHERE c.source_vial_id IS NOT NULL AND c.sample_type_id <> 'DNA'
              UNION ALL
              SELECT tube.vial_id, i.vial_id, tube.made_at
              FROM vf2402.vial tube JOIN vf2402.pool_ingredient i ON i.pool_id = tube.pool_id) p ON p.vial_id = w.at_vial_id
        LEFT JOIN event e ON e.vial_id = p.from_vial_id
    )
    -- a pool takes the highest count among its ingredients, so the worst path wins
    SELECT w.vial_id, max(w.thaws)::integer FROM walk w GROUP BY w.vial_id
$$;
COMMENT ON FUNCTION vial_thaw_count_at (date) IS 'SOP-014 thaw count of every vial at close of business on a date: own bench thaws and freezer events, plus the count inherited from the source vial or the highest ingredient of a pool at the moment of filling. DNA starts at zero.';

CREATE FUNCTION draw_consent_at (as_of date)
RETURNS TABLE (draw_id text, dog_id integer, signed_consent_id integer, consent_form_version_id text,
               allows_genetic_testing boolean, allows_other_laboratories boolean, allows_keeping_after_study boolean,
               withdrawal_received_on date, withdrawal_entered_on date, withdrawal_stops_pooled_serum boolean)
LANGUAGE sql STABLE AS $$
    SELECT d.draw_id, s.dog_id, f.signed_consent_id, f.consent_form_version_id,
           coalesce(f.allows_genetic_testing, false), coalesce(f.allows_other_laboratories, false), f.allows_keeping_after_study,
           w.notice_received_on, w.entered_on, coalesce(v.withdrawal_stops_pooled_serum, true)
    FROM vf2402.draw_timing d
    JOIN vf2402.subject s USING (subject_id)
    -- whoever owned the dog on the day of the draw
    LEFT JOIN vf2402.dog_ownership o ON o.dog_id = s.dog_id AND daterange(o.owned_from, o.owned_until) @> d.drawn_on
    -- that owner's latest form that covers the draw, under any subject number of the dog
    LEFT JOIN LATERAL (
        SELECT c.* FROM vf2402.signed_consent c
        WHERE c.dog_ownership_id = o.dog_ownership_id AND c.signed_on <= as_of
          AND (c.signed_on <= d.drawn_on OR c.covers_earlier_samples)
        ORDER BY c.signed_on DESC, c.signed_consent_id DESC LIMIT 1) f ON true
    LEFT JOIN vf2402.consent_form_version v ON v.consent_form_version_id = f.consent_form_version_id
    LEFT JOIN vf2402.consent_withdrawal w ON w.dog_ownership_id = o.dog_ownership_id AND w.notice_received_on <= as_of
$$;
COMMENT ON FUNCTION draw_consent_at (date) IS 'The consent form that governs each draw on a date, what it allows, and any withdrawal received by then. No form means nothing is allowed.';

CREATE FUNCTION vial_draw_consent_at (as_of date)
RETURNS TABLE (vial_id integer, draw_id text, share numeric, first_mixed_on date, dog_id integer, signed_consent_id integer, consent_form_version_id text,
               allows_genetic_testing boolean, allows_other_laboratories boolean, allows_keeping_after_study boolean,
               withdrawal_received_on date, withdrawal_entered_on date, is_stopped boolean)
LANGUAGE sql STABLE AS $$
    SELECT vs.vial_id, vs.draw_id, vs.share, vs.first_mixed_on, c.dog_id, c.signed_consent_id, c.consent_form_version_id,
           c.allows_genetic_testing, c.allows_other_laboratories, c.allows_keeping_after_study,
           c.withdrawal_received_on, c.withdrawal_entered_on,
           -- a withdrawal always stops the dog's own vials; serum mixed before the notice is stopped only if the form says so
           c.withdrawal_received_on IS NOT NULL
           AND (vs.first_mixed_on IS NULL OR c.withdrawal_stops_pooled_serum OR vs.first_mixed_on >= c.withdrawal_received_on)
    FROM vf2402.vial_share vs JOIN vf2402.draw_consent_at(as_of) c USING (draw_id)
$$;
COMMENT ON FUNCTION vial_draw_consent_at (date) IS 'For every vial and every draw in it: the consent form that governs that draw on a date, what it allows, and whether a withdrawal stops it. Use this to see which dog is the reason.';

CREATE FUNCTION vial_consent_at (as_of date)
RETURNS TABLE (vial_id integer, draw_count integer, form_versions text, is_covered boolean, is_stopped boolean,
               allows_genetic_testing boolean, allows_other_laboratories boolean, allows_keeping_after_study boolean,
               withdrawal_received_on date, withdrawal_entered_on date)
LANGUAGE sql STABLE AS $$
    SELECT p.vial_id, count(*)::integer,
           string_agg(DISTINCT p.consent_form_version_id, ' and ' ORDER BY p.consent_form_version_id),
           bool_and(p.signed_consent_id IS NOT NULL), bool_or(p.is_stopped),
           bool_and(p.allows_genetic_testing), bool_and(p.allows_other_laboratories),
           bool_and(coalesce(p.allows_keeping_after_study, false)),
           min(p.withdrawal_received_on) FILTER (WHERE p.is_stopped),
           min(p.withdrawal_entered_on)  FILTER (WHERE p.is_stopped)
    FROM vf2402.vial_draw_consent_at(as_of) p GROUP BY p.vial_id
$$;
COMMENT ON FUNCTION vial_consent_at (date) IS 'What the owners'' consent allows for every vial on a date. A pooled vial is allowed a use only if every owner in it allows it. is_stopped means a withdrawal reaches the vial; what reaches pooled serum depends on the form.';

CREATE FUNCTION vial_status_at (as_of date)
RETURNS TABLE (vial_id integer, status_id text, status_on date, volume_left_ul integer, freezer_id text, box_id text, box_position text)
LANGUAGE sql STABLE AS $$
    SELECT v.vial_id,
           CASE WHEN gone.yes THEN v.departure_type_id ELSE 'H' END,
           CASE WHEN gone.yes THEN v.left_on END,
           CASE WHEN gone.yes THEN 0 ELSE vf2402.vial_volume_left_ul(v.vial_id, vf2402.close_of_day(as_of)) END,
           CASE WHEN NOT gone.yes THEN bp.freezer_id END,
           vp.box_id, vp.box_position
    FROM vf2402.vial v
    CROSS JOIN LATERAL (SELECT coalesce(v.left_on <= as_of, false) AS yes) gone
    LEFT JOIN LATERAL (
        SELECT p.box_id, p.box_position FROM vf2402.vial_placement p
        WHERE p.vial_id = v.vial_id AND p.placed_at < vf2402.close_of_day(as_of)
        ORDER BY p.placed_at DESC LIMIT 1) vp ON true
    LEFT JOIN LATERAL (
        SELECT b.freezer_id FROM vf2402.box_placement b
        WHERE b.box_id = vp.box_id AND b.placed_at < vf2402.close_of_day(as_of)
        ORDER BY b.placed_at DESC LIMIT 1) bp ON true
    WHERE v.made_at < vf2402.close_of_day(as_of)
$$;
COMMENT ON FUNCTION vial_status_at (date) IS 'Status of every vial at close of business on a date: H on hand, S shipped, U used up, D destroyed; with volume left, freezer (on hand only) and last box and position.';

CREATE FUNCTION serology_result_at (as_of date)
RETURNS TABLE (draw_id text, serology_test_id text, serology_report_id text, outcome_as_reported text, titer_reading integer, is_correction boolean)
LANGUAGE sql STABLE AS $$
    SELECT r.draw_id, r.serology_test_id, r.serology_report_id, o.outcome_as_reported, o.titer_reading,
           r.replaced_serology_report_id IS NOT NULL
    FROM vf2402.serology_report r JOIN vf2402.serology_outcome o USING (serology_outcome_id)
    WHERE r.reported_on <= as_of
      AND NOT EXISTS (SELECT 1 FROM vf2402.serology_report later
                      WHERE later.replaced_serology_report_id = r.serology_report_id AND later.reported_on <= as_of)
$$;
COMMENT ON FUNCTION serology_result_at (date) IS 'The result that stood for each draw and test on a date. Where a report had been corrected by then, this is the correction.';


-- ############################################################################
-- 10. MONTHLY EXTRACT, layout 1.4
-- ############################################################################

CREATE FUNCTION extract_period_end () RETURNS date
LANGUAGE sql STABLE
RETURN coalesce(nullif(current_setting('vf2402.extract_period_end', true), '')::date,
                (date_trunc('month', now() AT TIME ZONE 'America/Phoenix') - interval '1 day')::date);
COMMENT ON FUNCTION extract_period_end () IS 'Last day the extract covers: the last day of last month, unless the session sets another, for example SET vf2402.extract_period_end = ''2026-03-31''.';

CREATE FUNCTION extract_row_at (period_end date)
RETURNS TABLE (vial_id integer, label text, subject_ids text, visit_id text, sample_type_id text, parent_vial_id integer,
               drawn_at_clinic_clock timestamp, frozen_at_phoenix_clock timestamp, hours_to_freezer numeric,
               thaw_count integer, filled_volume_ul integer, volume_left_ul integer, freezer_id text, box_id text, box_position text,
               status_id text, status_on date, shipment_id text, form_versions text, is_consent_ok boolean, withdrawn_on date,
               left_out_reason text)
LANGUAGE sql STABLE ROWS 10000 SET jit = off AS $$
    WITH status  AS MATERIALIZED (SELECT * FROM vf2402.vial_status_at(period_end)),
         thaws   AS MATERIALIZED (SELECT * FROM vf2402.vial_thaw_count_at(period_end)),
         consent AS MATERIALIZED (SELECT * FROM vf2402.vial_consent_at(period_end)),
    origin AS MATERIALIZED (
        SELECT vs.vial_id, string_agg(DISTINCT t.subject_id, ' ' ORDER BY t.subject_id) AS subject_ids,
               max(t.visit_id) AS visit_id, max(t.drawn_at_clinic_clock) AS drawn_at, max(t.frozen_at_phoenix_clock) AS frozen_at,
               max(t.hours_to_freezer) AS hours, bool_or(vs.first_mixed_on IS NOT NULL) AS is_pooled
        FROM vf2402.vial_share vs JOIN vf2402.draw_timing t USING (draw_id)
        GROUP BY vs.vial_id
    ), ready AS (
        SELECT v.vial_id, v.label, o.subject_ids, v.sample_type_id, v.source_vial_id, v.made_at, v.filled_volume_ul, v.shipment_id,
               CASE WHEN NOT o.is_pooled THEN o.visit_id  END AS visit_id,
               CASE WHEN NOT o.is_pooled THEN o.drawn_at  END AS drawn_at,
               CASE WHEN NOT o.is_pooled THEN o.frozen_at END AS frozen_at,
               CASE WHEN NOT o.is_pooled THEN o.hours     END AS hours,
               st.status_id, st.status_on, st.volume_left_ul, st.freezer_id, st.box_id, st.box_position,
               t.thaw_count, c.form_versions, c.is_covered AND NOT c.is_stopped AS is_consent_ok, c.withdrawal_received_on,
               CASE WHEN v.sample_type_id = 'POOL' THEN 'Pool mixing tube: not a sample type in the layout'
                    WHEN o.is_pooled THEN 'Pooled serum: more than one subject number'
                    WHEN NOT c.is_covered THEN 'No consent form covers this draw, so CONSENT_VER would be empty' END AS problem
        FROM vf2402.vial v
        JOIN status st USING (vial_id)
        JOIN thaws t USING (vial_id)
        JOIN consent c USING (vial_id)
        JOIN origin o USING (vial_id)
    ), ranked AS (
        SELECT r.*, row_number() OVER (PARTITION BY r.label, r.problem IS NULL ORDER BY r.made_at DESC) AS newest_first FROM ready r
    )
    SELECT r.vial_id, r.label, r.subject_ids, r.visit_id, r.sample_type_id, r.source_vial_id,
           r.drawn_at, r.frozen_at, r.hours, r.thaw_count, r.filled_volume_ul, r.volume_left_ul,
           r.freezer_id, r.box_id, r.box_position, r.status_id, r.status_on,
           CASE WHEN r.status_id = 'S' THEN r.shipment_id END, r.form_versions, r.is_consent_ok, r.withdrawal_received_on,
           coalesce(r.problem, CASE WHEN r.newest_first > 1 THEN 'Label since put on another vial: VIAL_ID would appear twice' END)
    FROM ranked r
$$;
COMMENT ON FUNCTION extract_row_at (date) IS 'One row for every vial registered by a date, with the facts the extract needs and, where layout 1.4 cannot take the vial, the reason.';

CREATE VIEW monthly_extract AS
WITH extract_row AS MATERIALIZED (SELECT * FROM extract_row_at(extract_period_end()))
SELECT r.label                                                     AS "VIAL_ID",
       r.subject_ids                                               AS "SUBJECT_ID",
       r.visit_id                                                  AS "VISIT",
       r.sample_type_id                                            AS "SAMPLE_TYPE",
       parent.label                                                AS "PARENT_ID",
       to_char(r.drawn_at_clinic_clock, 'YYYY-MM-DD HH24:MI')      AS "DRAW_DTTM",
       to_char(r.frozen_at_phoenix_clock, 'YYYY-MM-DD HH24:MI')    AS "FREEZE_DTTM",
       round(r.hours_to_freezer, 1)::numeric(4,1)                  AS "HOURS_TO_FREEZE",
       r.thaw_count                                                AS "THAW_CT",
       r.filled_volume_ul                                          AS "FILLED_UL",
       r.volume_left_ul                                            AS "LEFT_UL",
       r.freezer_id                                                AS "FREEZER",
       r.box_id                                                    AS "BOX",
       r.box_position                                              AS "POSITION",
       r.status_id                                                 AS "STATUS",
       to_char(r.status_on, 'YYYY-MM-DD')                          AS "STATUS_DT",
       r.shipment_id                                               AS "SHIPMENT_NO",
       r.form_versions                                             AS "CONSENT_VER",
       CASE WHEN r.is_consent_ok THEN 'Y' ELSE 'N' END             AS "CONSENT_OK",
       to_char(r.withdrawn_on, 'YYYY-MM-DD')                       AS "WITHDRAWN_DT"
FROM extract_row r
LEFT JOIN extract_row parent ON parent.vial_id = r.parent_vial_id AND parent.left_out_reason IS NULL
WHERE r.left_out_reason IS NULL
ORDER BY r.label;
COMMENT ON VIEW monthly_extract IS 'The monthly file for Palo Cristi, layout 1.4 of 16 February 2026: the 20 fields, in order, for every vial the layout can take. Column names are in capitals because they are the file''s field names. Vials the layout cannot take are in monthly_extract_companion.';
COMMENT ON COLUMN monthly_extract."VIAL_ID" IS 'Label on the tube. Where a label has been used twice, the newer vial is here and the older one is in the companion.';
COMMENT ON COLUMN monthly_extract."SUBJECT_ID" IS 'Subject number the draw was taken under.';
COMMENT ON COLUMN monthly_extract."VISIT" IS 'ENR, M03, M06 or M12.';
COMMENT ON COLUMN monthly_extract."SAMPLE_TYPE" IS 'SER, EDT or DNA.';
COMMENT ON COLUMN monthly_extract."PARENT_ID" IS 'Label of the vial it was filled from. Empty if none, or if that vial is not in this file.';
COMMENT ON COLUMN monthly_extract."DRAW_DTTM" IS 'Draw date and time as on the tube card, by the clinic clock.';
COMMENT ON COLUMN monthly_extract."FREEZE_DTTM" IS 'Date and time the draw was frozen, by the Phoenix clock. Vials filled later carry the time of their draw.';
COMMENT ON COLUMN monthly_extract."HOURS_TO_FREEZE" IS 'True hours from draw to freezer, one decimal. Allows for the clinic clock, so it can differ by an hour from the two times beside it.';
COMMENT ON COLUMN monthly_extract."THAW_CT" IS 'Thaw count under SOP-014.';
COMMENT ON COLUMN monthly_extract."FILLED_UL" IS 'Microliters filled.';
COMMENT ON COLUMN monthly_extract."LEFT_UL" IS 'Microliters left. 0 if the vial has left.';
COMMENT ON COLUMN monthly_extract."FREEZER" IS 'Freezer. Empty if the vial has left.';
COMMENT ON COLUMN monthly_extract."BOX" IS 'Box. For a vial that has left, the last one.';
COMMENT ON COLUMN monthly_extract."POSITION" IS 'Position. For a vial that has left, the last one.';
COMMENT ON COLUMN monthly_extract."STATUS" IS 'H on hand, S shipped, U used up, D destroyed.';
COMMENT ON COLUMN monthly_extract."STATUS_DT" IS 'Day the vial left.';
COMMENT ON COLUMN monthly_extract."SHIPMENT_NO" IS 'Shipment it left in.';
COMMENT ON COLUMN monthly_extract."CONSENT_VER" IS 'Form that governs the draw at the end of the period.';
COMMENT ON COLUMN monthly_extract."CONSENT_OK" IS 'Y if a form covers the draw and no withdrawal has stopped it, at the end of the period. Says nothing about genetic testing or other laboratories.';
COMMENT ON COLUMN monthly_extract."WITHDRAWN_DT" IS 'Day the clinic received the withdrawal.';

CREATE VIEW monthly_extract_companion AS
WITH extract_row AS MATERIALIZED (SELECT * FROM extract_row_at(extract_period_end()))
SELECT r.vial_id                                                   AS vial_number,
       r.label,
       coalesce(r.left_out_reason, 'In the main file, but the vial it was filled from is not, so PARENT_ID is empty there') AS why_listed,
       r.left_out_reason IS NULL                                   AS is_in_main_file,
       r.subject_ids,
       r.visit_id,
       r.sample_type_id,
       r.parent_vial_id                                            AS parent_vial_number,
       parent.label                                                AS parent_label,
       parent_tube.pool_id                                         AS filled_from_pool_id,
       to_char(v.made_at AT TIME ZONE 'America/Phoenix', 'YYYY-MM-DD HH24:MI') AS made_at_phoenix_clock,
       to_char(r.drawn_at_clinic_clock, 'YYYY-MM-DD HH24:MI')      AS drawn_at_clinic_clock,
       to_char(r.frozen_at_phoenix_clock, 'YYYY-MM-DD HH24:MI')    AS frozen_at_phoenix_clock,
       round(r.hours_to_freezer, 1)                                AS hours_to_freezer,
       r.thaw_count, r.filled_volume_ul, r.volume_left_ul, r.freezer_id, r.box_id, r.box_position,
       r.status_id, r.status_on, r.shipment_id, r.form_versions, r.is_consent_ok, r.withdrawn_on
FROM extract_row r
JOIN vial v USING (vial_id)
LEFT JOIN extract_row parent ON parent.vial_id = r.parent_vial_id
LEFT JOIN vial parent_tube ON parent_tube.vial_id = r.parent_vial_id
WHERE r.left_out_reason IS NOT NULL OR parent.left_out_reason IS NOT NULL
ORDER BY r.vial_id;
COMMENT ON VIEW monthly_extract_companion IS 'Companion file sent beside the monthly extract: every vial layout 1.4 cannot take, with the reason, and every vial whose parent had to be left blank. Together the two files account for every vial.';
COMMENT ON COLUMN monthly_extract_companion.vial_number IS 'Permanent number of the tube (vial.vial_id).';
COMMENT ON COLUMN monthly_extract_companion.label IS 'Label on the tube.';
COMMENT ON COLUMN monthly_extract_companion.why_listed IS 'Why the vial, or its parent, is not in the main file.';
COMMENT ON COLUMN monthly_extract_companion.is_in_main_file IS 'Yes if the vial is in the main file and is listed here only for its parent.';
COMMENT ON COLUMN monthly_extract_companion.subject_ids IS 'Every subject number in the vial, with a space between.';
COMMENT ON COLUMN monthly_extract_companion.visit_id IS 'Visit. Empty for pooled serum.';
COMMENT ON COLUMN monthly_extract_companion.sample_type_id IS 'SER, EDT, DNA or POOL.';
COMMENT ON COLUMN monthly_extract_companion.parent_vial_number IS 'Permanent number of the tube it was filled from.';
COMMENT ON COLUMN monthly_extract_companion.parent_label IS 'Label of the tube it was filled from.';
COMMENT ON COLUMN monthly_extract_companion.filled_from_pool_id IS 'Pool it was filled from, if any.';
COMMENT ON COLUMN monthly_extract_companion.made_at_phoenix_clock IS 'When this vial was filled.';
COMMENT ON COLUMN monthly_extract_companion.drawn_at_clinic_clock IS 'Draw date and time on the tube card. Empty for pooled serum.';
COMMENT ON COLUMN monthly_extract_companion.frozen_at_phoenix_clock IS 'When the draw was frozen. Empty for pooled serum.';
COMMENT ON COLUMN monthly_extract_companion.hours_to_freezer IS 'True hours from draw to freezer. Empty for pooled serum.';
COMMENT ON COLUMN monthly_extract_companion.thaw_count IS 'Thaw count under SOP-014.';
COMMENT ON COLUMN monthly_extract_companion.filled_volume_ul IS 'Microliters filled.';
COMMENT ON COLUMN monthly_extract_companion.volume_left_ul IS 'Microliters left. 0 if the vial has left.';
COMMENT ON COLUMN monthly_extract_companion.freezer_id IS 'Freezer. Empty if the vial has left.';
COMMENT ON COLUMN monthly_extract_companion.box_id IS 'Box, or the last one.';
COMMENT ON COLUMN monthly_extract_companion.box_position IS 'Position, or the last one.';
COMMENT ON COLUMN monthly_extract_companion.status_id IS 'H on hand, S shipped, U used up, D destroyed.';
COMMENT ON COLUMN monthly_extract_companion.status_on IS 'Day the vial left.';
COMMENT ON COLUMN monthly_extract_companion.shipment_id IS 'Shipment it left in.';
COMMENT ON COLUMN monthly_extract_companion.form_versions IS 'Consent form that governs each draw in it. Empty if none does.';
COMMENT ON COLUMN monthly_extract_companion.is_consent_ok IS 'Yes if a form covers every draw in it and no withdrawal has stopped it.';
COMMENT ON COLUMN monthly_extract_companion.withdrawn_on IS 'Day the clinic received the withdrawal that stops it.';

CREATE VIEW open_item AS
SELECT 'Withdrawn, still on hand: to be destroyed' AS item_type, v.label AS item, 'vial number ' || v.vial_id || ', notice received ' || c.withdrawal_received_on AS detail
FROM vial v JOIN vial_consent_at((now() AT TIME ZONE 'America/Phoenix')::date) c USING (vial_id)
WHERE v.left_on IS NULL AND c.is_stopped
UNION ALL
SELECT 'Draw not covered by any consent form', c.draw_id, t.subject_id || ', drawn ' || t.drawn_on
FROM draw_consent_at((now() AT TIME ZONE 'America/Phoenix')::date) c JOIN draw_timing t USING (draw_id)
WHERE c.signed_consent_id IS NULL
UNION ALL
SELECT 'Microchip to be read again', s.subject_id, coalesce('on file as ' || s.microchip_as_recorded, 'none on file')
FROM subject s JOIN dog d USING (dog_id) WHERE d.microchip_number IS NULL
UNION ALL
SELECT 'Volume taken from the source vial not recorded', v.label, 'vial number ' || v.vial_id
FROM vial v WHERE v.source_vial_id IS NOT NULL AND v.source_volume_ul IS NULL
UNION ALL
SELECT 'Went into a pool without a thaw record', v.label, i.pool_id
FROM pool_ingredient i JOIN vial v USING (vial_id)
WHERE NOT EXISTS (SELECT 1 FROM thaw t WHERE t.vial_id = i.vial_id AND t.pool_id = i.pool_id)
UNION ALL
SELECT 'Filled from a frozen vial without a thaw record that day', v.label, 'from ' || src.label
FROM vial v JOIN vial src ON src.vial_id = v.source_vial_id
WHERE src.sample_type_id <> 'POOL'
  AND NOT EXISTS (SELECT 1 FROM thaw t WHERE t.vial_id = src.vial_id AND t.thawed_at BETWEEN v.made_at - interval '24 hours' AND v.made_at)
UNION ALL
SELECT 'On hand without a storage position', v.label, 'vial number ' || v.vial_id
FROM vial v
WHERE v.left_on IS NULL AND NOT EXISTS (SELECT 1 FROM vial_placement p WHERE p.vial_id = v.vial_id AND p.removed_at IS NULL);
COMMENT ON VIEW open_item IS 'Work list of records that break a rule the database reports but does not refuse. Run weekly.';
COMMENT ON COLUMN open_item.item_type IS 'What is wrong.';
COMMENT ON COLUMN open_item.item IS 'Vial label, draw number or subject number.';
COMMENT ON COLUMN open_item.detail IS 'What is needed to find it.';

COMMIT;
