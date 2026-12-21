# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DA-STD-04\_database\_standards.pdf

[Open the file](inputs/DA-STD-04_database_standards.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DA-STD-04 rev 7
Page 1
Database Standards: Application Schemas
Lodgepole Travel Centers, Data Architecture. DA-STD-04, revision 7, effective August 3, 2026. Owner:
Noah Ramos. Applies to new schemas in ltcapp (PostgreSQL 16).
1. Schemas and names
1.1  One schema per application. The schema script creates it. core holds shared customer, site,
product and employee data. Applications reference it and never copy or change it.
1.2  Lower case, underscores, full words where they fit. Table names are singular. No reserved words.
1.3  Name every constraint and index, using the suffixes below. Shorten the table name if the result
would pass 63 characters.
Object
Pattern
Example
Primary key
table_pk
site_pk
Unique
table_column_uq
customer_no_uq
Foreign key
table_parent_fk
customer_parent_fk
Check
table_rule_ck
site_ownership_ck
Exclusion
table_rule_ex
rate_dates_ex
Index
table_column_ix
customer_parent_ix
View
v_name
v_open_site
Function
fn_name
fn_site_on
2. Keys and columns
2.1  Every table has a single-column surrogate key, table_id bigint generated always as
identity. Code tables are the exception: the code is the key.
2.2  Where the business has its own identifier, it also gets a unique constraint. Where it does not, put a
unique or exclusion constraint on whatever makes a row the same row.
2.3  Foreign keys are declared, always. Index every foreign key column unless an existing index already
leads with it.
2.4  Prices and price adjustments are dollars per gallon, numeric(9,4), stored positive. The column
name says which way it goes. No floating point anywhere.
2.5  Any list the business might add to is a code table: x_code, x_name, sort_order, active_flag.
No enum types. A check constraint is fine for a fixed pair such as Y/N.
2.6  Every table except code tables carries created_at, created_by, updated_at, updated_by.
The first two default to now() and current_user. The application fills the last two. These record
database activity. If the business wants to know who did something, that is a business column.
2.7  Do not store what can be worked out from other columns in the schema.
3. Dates
3.1  Dated rows use effective_date and end_date, type date. Both days are included. A null
end_date means open-ended.
3.2  Check that end_date is not before effective_date.
3.3  Where two rows may not overlap, the database stops it, with an exclusion constraint on
daterange(effective_date, end_date, '[]'). btree_gist is already installed in every ltcapp
database. If you test on your own copy, run CREATE EXTENSION btree_gist first and leave it out of
the delivered script.

--- page 2 of 2 ---
DA-STD-04 rev 7
Page 2
4. Rules and where they live
4.1  If a constraint can hold a rule, use a constraint. If it takes more than one row or table, use a trigger
only when bad data would reach a customer. Anything left to the application is listed in the header
comment of the script.
5. Views and functions
5.1  List the columns. No SELECT *.
5.2  A read that needs an argument is a SQL function marked STABLE that returns a table. A view that
answers the same question for today calls the function, so the rule is written once.
5.3  current_date may appear in a view. It may not appear in a function that takes a date.
6. Comments
6.1  COMMENT ON every table, view, function and column. Audit columns are exempt.
6.2  A table comment opens by saying what one row is. A column comment says what the value means,
with its unit. Repeating the column name is not a comment.
7. Scripts
7.1  The model script runs top to bottom in an empty database that has core in it: schema, code tables,
tables, constraints, indexes, code rows, functions, views, comments.
7.2  Load scripts are separate, run in one transaction, and look up surrogate keys by business key. No
surrogate key values typed in. End with a query that counts the rows in each table.
7.3  Grants are done by the DBA team from the release ticket. Leave them out.
7.4  Start each script with a header: file, purpose, author, date, and any decisions a reader would
otherwise have to ask about.
8. Diagrams
8.1  One page, PDF, 11 x 17 landscape, crow’s foot notation, readable when printed. Show every table
in the schema with its columns, types, and PK, FK and unique marks. Tables from other schemas appear
as a name and key only, in a different shade.
```

## core\_subset.sql

[Open the file](inputs/core_subset.sql) · SQL code, 50 KB

```
--
-- PostgreSQL database dump
--
-- Database: ltcapp      Schema: core (subset)
-- Taken 2026-11-10 06:15 from ltcapp prod, server 16.4
-- Contents: core.site (all), core.product (motor fuels and DEF), core.employee (fleet
-- sales and pricing desk), core.customer (customer_type_code = 'FLT' only)
--

SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

CREATE SCHEMA core;
COMMENT ON SCHEMA core IS 'Enterprise reference data. Owned by Data Architecture. Read-only to applications.';

CREATE TABLE core.site (
    site_id        bigint       NOT NULL,
    site_no        smallint     NOT NULL,
    site_name      varchar(60)  NOT NULL,
    city           varchar(40)  NOT NULL,
    state_code     char(2)      NOT NULL,
    highway        varchar(10),
    ownership_code char(1)      NOT NULL,
    opened_date    date         NOT NULL,
    closed_date    date,
    CONSTRAINT site_ownership_ck CHECK (ownership_code IN ('C','F'))
);
COMMENT ON TABLE core.site IS 'One row per travel center, open or closed.';
COMMENT ON COLUMN core.site.site_no IS 'Store number used on signs, invoices and the POS.';
COMMENT ON COLUMN core.site.ownership_code IS 'C = company store, F = franchise.';
COMMENT ON COLUMN core.site.closed_date IS 'Last day of business. Null while open.';

CREATE TABLE core.product (
    product_id         bigint       NOT NULL,
    product_code       varchar(8)   NOT NULL,
    product_name       varchar(60)  NOT NULL,
    product_class_code varchar(10)  NOT NULL
);
COMMENT ON TABLE core.product IS 'One row per product sold at the pump.';

CREATE TABLE core.employee (
    employee_id bigint       NOT NULL,
    employee_no char(6)      NOT NULL,
    first_name  varchar(40)  NOT NULL,
    last_name   varchar(40)  NOT NULL,
    job_title   varchar(60)
);
COMMENT ON TABLE core.employee IS 'One row per employee, from the nightly HR feed.';

CREATE TABLE core.customer (
    customer_id        bigint       NOT NULL,
    customer_no        char(6)      NOT NULL,
    customer_name      varchar(80)  NOT NULL,
    customer_type_code char(3)      NOT NULL,
    parent_customer_id bigint,
    city               varchar(40),
    state_code         char(2),
    opened_date        date         NOT NULL,
    closed_date        date
);
COMMENT ON TABLE core.customer IS 'One row per billed customer account.';
COMMENT ON COLUMN core.customer.customer_no IS 'Account number, zero-filled to six.';
COMMENT ON COLUMN core.customer.parent_customer_id IS 'Account this one rolls up to. One level only: a parent never has a parent.';
COMMENT ON COLUMN core.customer.closed_date IS 'Last day the account could buy. Null while open.';

INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1005, 101, 'Lodgepole Travel Center Sidney', 'Sidney', 'NE', 'I-80', 'C', '1968-05-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1007, 102, 'Lodgepole Travel Center Ogallala', 'Ogallala', 'NE', 'I-80', 'C', '1969-10-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1010, 103, 'Lodgepole Travel Center Kimball', 'Kimball', 'NE', 'I-80', 'C', '1970-10-20', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1013, 104, 'Lodgepole Travel Center Scottsbluff', 'Scottsbluff', 'NE', 'US-26', 'C', '1971-10-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1017, 105, 'Lodgepole Travel Center North Platte', 'North Platte', 'NE', 'I-80', 'C', '1972-07-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1019, 106, 'Lodgepole Travel Center Cheyenne', 'Cheyenne', 'WY', 'I-80', 'C', '1973-04-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1022, 107, 'Lodgepole Travel Center Sterling', 'Sterling', 'CO', 'I-76', 'C', '1974-01-07', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1025, 108, 'Lodgepole Travel Center Alliance', 'Alliance', 'NE', 'US-385', 'C', '1974-09-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1029, 109, 'Lodgepole Travel Center Kearney', 'Kearney', 'NE', 'I-80', 'C', '1975-05-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1031, 110, 'Lodgepole Travel Center Torrington', 'Torrington', 'WY', 'US-26', 'C', '1976-01-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1034, 111, 'Lodgepole Travel Center Oak Grove', 'Oak Grove', 'MO', 'I-70', 'C', '1976-08-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1037, 112, 'Lodgepole Travel Center Hudson', 'Hudson', 'CO', 'I-76', 'C', '1977-04-13', '2026-10-15');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1041, 113, 'Lodgepole Travel Center Wamsutter', 'Wamsutter', 'WY', 'I-80', 'C', '1977-11-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1043, 114, 'Lodgepole Travel Center Kingdom City', 'Kingdom City', 'MO', 'I-70', 'C', '1978-06-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1046, 115, 'Lodgepole Travel Center Rawlins', 'Rawlins', 'WY', 'I-80', 'C', '1979-01-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1049, 116, 'Lodgepole Travel Center Murdo', 'Murdo', 'SD', 'I-90', 'F', '1979-07-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1053, 118, 'Lodgepole Travel Center Onawa', 'Onawa', 'IA', 'I-29', 'F', '1980-01-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1055, 119, 'Lodgepole Travel Center Tonkawa', 'Tonkawa', 'OK', 'I-35', 'C', '1980-09-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1058, 120, 'Lodgepole Travel Center Goodland', 'Goodland', 'KS', 'I-70', 'C', '1981-03-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1061, 121, 'Lodgepole Travel Center Abilene', 'Abilene', 'KS', 'I-70', 'C', '1981-09-20', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1065, 122, 'Lodgepole Travel Center Mound City', 'Mound City', 'MO', 'I-29', 'C', '1982-04-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1067, 123, 'Lodgepole Travel Center Hardin', 'Hardin', 'MT', 'I-90', 'C', '1982-10-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1070, 124, 'Lodgepole Travel Center Salina', 'Salina', 'UT', 'I-70', 'C', '1983-04-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1073, 125, 'Lodgepole Travel Center Williamsburg', 'Williamsburg', 'IA', 'I-80', 'C', '1983-10-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1077, 126, 'Lodgepole Travel Center Miles City', 'Miles City', 'MT', 'I-94', 'C', '1984-03-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1079, 127, 'Lodgepole Travel Center Mitchell', 'Mitchell', 'SD', 'I-90', 'C', '1984-09-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1082, 128, 'Lodgepole Travel Center Evanston', 'Evanston', 'WY', 'I-80', 'C', '1985-03-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1085, 129, 'Lodgepole Travel Center Douglas', 'Douglas', 'WY', 'I-25', 'C', '1985-10-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1089, 130, 'Lodgepole Travel Center Lusk', 'Lusk', 'WY', 'US-85', 'C', '1986-03-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1091, 131, 'Lodgepole Travel Center Hays', 'Hays', 'KS', 'I-70', 'C', '1986-09-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1094, 132, 'Lodgepole Travel Center Grand Junction', 'Grand Junction', 'CO', 'I-70', 'C', '1987-02-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1097, 134, 'Lodgepole Travel Center Green River', 'Green River', 'UT', 'I-70', 'C', '1987-09-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1101, 135, 'Lodgepole Travel Center Rapid City', 'Rapid City', 'SD', 'I-90', 'C', '1988-02-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1103, 136, 'Lodgepole Travel Center O''Neill', 'O''Neill', 'NE', 'US-20', 'C', '1988-08-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1106, 137, 'Lodgepole Travel Center Billings', 'Billings', 'MT', 'I-90', 'C', '1989-01-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1109, 139, 'Lodgepole Travel Center Cozad', 'Cozad', 'NE', 'I-80', 'C', '1989-06-08', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1113, 140, 'Lodgepole Travel Center WaKeeney', 'WaKeeney', 'KS', 'I-70', 'C', '1989-12-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1115, 141, 'Lodgepole Travel Center Sioux City', 'Sioux City', 'IA', 'I-29', 'C', '1990-05-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1118, 142, 'Lodgepole Travel Center Missouri Valley', 'Missouri Valley', 'IA', 'I-29', 'C', '1990-11-13', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1121, 143, 'Lodgepole Travel Center Gretna', 'Gretna', 'NE', 'I-80', 'C', '1991-03-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1125, 144, 'Lodgepole Travel Center Chamberlain', 'Chamberlain', 'SD', 'I-90', 'C', '1991-09-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1127, 145, 'Lodgepole Travel Center Paxton', 'Paxton', 'NE', 'I-80', 'C', '1992-03-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1130, 146, 'Lodgepole Travel Center Rock Port', 'Rock Port', 'MO', 'I-29', 'C', '1992-07-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1133, 149, 'Lodgepole Travel Center Sheridan', 'Sheridan', 'WY', 'I-90', 'C', '1993-01-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1137, 150, 'Lodgepole Travel Center Newton', 'Newton', 'IA', 'I-80', 'C', '1993-05-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1139, 151, 'Lodgepole Travel Center Pine Bluffs', 'Pine Bluffs', 'WY', 'I-80', 'C', '1993-11-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1142, 152, 'Lodgepole Travel Center Joplin', 'Joplin', 'MO', 'I-44', 'C', '1994-04-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1145, 153, 'Lodgepole Travel Center Aurora', 'Aurora', 'NE', 'I-80', 'C', '1994-09-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1149, 154, 'Lodgepole Travel Center Gothenburg', 'Gothenburg', 'NE', 'I-80', 'C', '1995-02-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1151, 155, 'Lodgepole Travel Center Columbus', 'Columbus', 'NE', 'US-81', 'C', '1995-06-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1154, 156, 'Lodgepole Travel Center Stuart', 'Stuart', 'IA', 'I-80', 'C', '1995-11-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1157, 157, 'Lodgepole Travel Center Wheatland', 'Wheatland', 'WY', 'I-25', 'C', '1996-05-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1161, 158, 'Lodgepole Travel Center Norfolk', 'Norfolk', 'NE', 'US-81', 'C', '1996-10-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1163, 159, 'Lodgepole Travel Center Emporia', 'Emporia', 'KS', 'I-35', 'C', '1997-03-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1166, 160, 'Lodgepole Travel Center South Sioux City', 'South Sioux City', 'NE', 'US-77', 'C', '1997-08-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1169, 161, 'Lodgepole Travel Center Newton', 'Newton', 'KS', 'I-135', 'C', '1997-12-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1173, 162, 'Lodgepole Travel Center Fountain', 'Fountain', 'CO', 'I-25', 'C', '1998-05-13', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1175, 163, 'Lodgepole Travel Center St. Joseph', 'St. Joseph', 'MO', 'I-29', 'C', '1998-09-29', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1178, 166, 'Lodgepole Travel Center Ames', 'Ames', 'IA', 'I-35', 'C', '1999-03-10', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1181, 167, 'Lodgepole Travel Center Lincoln', 'Lincoln', 'NE', 'I-80', 'C', '1999-07-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1185, 168, 'Lodgepole Travel Center Ottawa', 'Ottawa', 'KS', 'I-35', 'C', '1999-12-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1187, 170, 'Lodgepole Travel Center Casper', 'Casper', 'WY', 'I-25', 'C', '2000-04-29', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1190, 171, 'Lodgepole Travel Center Gillette', 'Gillette', 'WY', 'I-90', 'C', '2000-10-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1193, 172, 'Lodgepole Travel Center Limon', 'Limon', 'CO', 'I-70', 'C', '2001-02-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1197, 173, 'Lodgepole Travel Center Omaha', 'Omaha', 'NE', 'I-80', 'C', '2001-07-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1199, 175, 'Lodgepole Travel Center Russell', 'Russell', 'KS', 'I-70', 'C', '2001-11-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1202, 176, 'Lodgepole Travel Center Valentine', 'Valentine', 'NE', 'US-20', 'F', '2002-05-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1205, 178, 'Lodgepole Travel Center El Reno', 'El Reno', 'OK', 'I-40', 'C', '2002-09-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1209, 179, 'Lodgepole Travel Center Chadron', 'Chadron', 'NE', 'US-20', 'C', '2003-01-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1211, 180, 'Lodgepole Travel Center Altoona', 'Altoona', 'IA', 'I-80', 'C', '2003-07-02', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1214, 181, 'Lodgepole Travel Center Greenwood', 'Greenwood', 'NE', 'I-80', 'C', '2003-10-22', '2026-08-31');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1217, 182, 'Lodgepole Travel Center Clinton', 'Clinton', 'OK', 'I-40', 'C', '2004-04-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1221, 183, 'Lodgepole Travel Center Lexington', 'Lexington', 'NE', 'I-80', 'C', '2004-08-05', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1223, 184, 'Lodgepole Travel Center Wellington', 'Wellington', 'CO', 'I-25', 'C', '2004-12-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1226, 187, 'Lodgepole Travel Center Boonville', 'Boonville', 'MO', 'I-70', 'C', '2005-04-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1229, 188, 'Lodgepole Travel Center Davenport', 'Davenport', 'IA', 'I-80', 'C', '2005-10-02', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1233, 189, 'Lodgepole Travel Center Sundance', 'Sundance', 'WY', 'I-90', 'C', '2006-02-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1235, 190, 'Lodgepole Travel Center Burlington', 'Burlington', 'CO', 'I-70', 'C', '2006-07-04', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1238, 191, 'Lodgepole Travel Center Springfield', 'Springfield', 'MO', 'I-44', 'C', '2006-11-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1241, 192, 'Lodgepole Travel Center Belgrade', 'Belgrade', 'MT', 'I-90', 'C', '2007-03-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1245, 193, 'Lodgepole Travel Center Butte', 'Butte', 'MT', 'I-90', 'C', '2007-08-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1247, 194, 'Lodgepole Travel Center Rifle', 'Rifle', 'CO', 'I-70', 'C', '2007-12-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1250, 195, 'Lodgepole Travel Center Green River', 'Green River', 'WY', 'I-80', 'C', '2008-05-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1253, 196, 'Lodgepole Travel Center Garden City', 'Garden City', 'KS', 'US-83', 'C', '2008-09-06', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1257, 197, 'Lodgepole Travel Center Guymon', 'Guymon', 'OK', 'US-54', 'C', '2009-01-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1259, 198, 'Lodgepole Travel Center Pueblo', 'Pueblo', 'CO', 'I-25', 'C', '2009-06-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1262, 200, 'Lodgepole Travel Center Laramie', 'Laramie', 'WY', 'I-80', 'C', '2009-10-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1265, 202, 'Lodgepole Travel Center Wichita', 'Wichita', 'KS', 'I-35', 'C', '2010-02-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1269, 204, 'Lodgepole Travel Center Beaver', 'Beaver', 'UT', 'I-15', 'C', '2010-06-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1271, 205, 'Lodgepole Travel Center Loveland', 'Loveland', 'CO', 'I-25', 'C', '2010-11-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1274, 207, 'Lodgepole Travel Center Spearfish', 'Spearfish', 'SD', 'I-90', 'C', '2011-03-30', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1277, 209, 'Lodgepole Travel Center Walsenburg', 'Walsenburg', 'CO', 'I-25', 'C', '2011-07-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1281, 210, 'Lodgepole Travel Center Rock Springs', 'Rock Springs', 'WY', 'I-80', 'C', '2011-11-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1283, 211, 'Lodgepole Travel Center Salt Lake City', 'Salt Lake City', 'UT', 'I-80', 'C', '2012-04-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1286, 212, 'Lodgepole Travel Center Wheat Ridge', 'Wheat Ridge', 'CO', 'I-70', 'C', '2012-07-31', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1289, 213, 'Lodgepole Travel Center Pratt', 'Pratt', 'KS', 'US-54', 'F', '2012-12-08', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1293, 214, 'Lodgepole Travel Center Clear Lake', 'Clear Lake', 'IA', 'I-35', 'C', '2013-04-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1295, 215, 'Lodgepole Travel Center Junction City', 'Junction City', 'KS', 'I-70', 'C', '2013-08-31', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1298, 216, 'Lodgepole Travel Center Sayre', 'Sayre', 'OK', 'I-40', 'F', '2014-01-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1301, 217, 'Lodgepole Travel Center Trinidad', 'Trinidad', 'CO', 'I-25', 'C', '2014-05-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1305, 218, 'Lodgepole Travel Center Buffalo', 'Buffalo', 'WY', 'I-25', 'C', '2014-10-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1307, 220, 'Lodgepole Travel Center Grand Island', 'Grand Island', 'NE', 'I-80', 'C', '2015-02-07', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1310, 221, 'Lodgepole Travel Center Hastings', 'Hastings', 'NE', 'US-281', 'C', '2015-06-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1313, 222, 'Lodgepole Travel Center Dodge City', 'Dodge City', 'KS', 'US-50', 'C', '2015-10-11', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1317, 223, 'Lodgepole Travel Center Osceola', 'Osceola', 'IA', 'I-35', 'F', '2016-01-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1319, 224, 'Lodgepole Travel Center Topeka', 'Topeka', 'KS', 'I-70', 'C', '2016-06-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1322, 225, 'Lodgepole Travel Center Nephi', 'Nephi', 'UT', 'I-15', 'F', '2016-10-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1325, 227, 'Lodgepole Travel Center Sioux Falls', 'Sioux Falls', 'SD', 'I-90', 'C', '2017-03-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1329, 228, 'Lodgepole Travel Center Big Springs', 'Big Springs', 'NE', 'I-80', 'C', '2017-06-14', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1331, 231, 'Lodgepole Travel Center Commerce City', 'Commerce City', 'CO', 'I-25', 'C', '2017-10-15', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1334, 232, 'Lodgepole Travel Center Avoca', 'Avoca', 'IA', 'I-80', 'C', '2018-02-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1337, 233, 'Lodgepole Travel Center Holdrege', 'Holdrege', 'NE', 'US-6', 'F', '2018-06-18', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1341, 234, 'Lodgepole Travel Center McPherson', 'McPherson', 'KS', 'I-135', 'C', '2018-10-23', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1343, 235, 'Lodgepole Travel Center Oakley', 'Oakley', 'KS', 'I-70', 'C', '2019-03-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1346, 236, 'Lodgepole Travel Center York', 'York', 'NE', 'I-80', 'C', '2019-06-27', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1349, 237, 'Lodgepole Travel Center Julesburg', 'Julesburg', 'CO', 'I-76', 'C', '2019-11-25', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1353, 238, 'Lodgepole Travel Center Fort Morgan', 'Fort Morgan', 'CO', 'I-76', 'C', '2020-03-19', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1355, 239, 'Lodgepole Travel Center Liberal', 'Liberal', 'KS', 'US-83', 'C', '2020-07-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1358, 240, 'Lodgepole Travel Center Moorcroft', 'Moorcroft', 'WY', 'I-90', 'C', '2020-11-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1361, 241, 'Lodgepole Travel Center Glendive', 'Glendive', 'MT', 'I-94', 'F', '2021-02-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1365, 242, 'Lodgepole Travel Center McCook', 'McCook', 'NE', 'US-83', 'C', '2021-07-26', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1367, 243, 'Lodgepole Travel Center Bridgeport', 'Bridgeport', 'NE', 'US-385', 'C', '2021-11-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1370, 244, 'Lodgepole Travel Center Wall', 'Wall', 'SD', 'I-90', 'C', '2022-03-12', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1373, 245, 'Lodgepole Travel Center Brookings', 'Brookings', 'SD', 'I-29', 'C', '2022-07-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1377, 246, 'Lodgepole Travel Center Colby', 'Colby', 'KS', 'I-70', 'C', '2022-11-24', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1379, 248, 'Lodgepole Travel Center Salina', 'Salina', 'KS', 'I-70', 'C', '2023-03-17', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1382, 249, 'Lodgepole Travel Center Grinnell', 'Grinnell', 'IA', 'I-80', 'C', '2023-07-03', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1385, 250, 'Lodgepole Travel Center Fruita', 'Fruita', 'CO', 'I-70', 'C', '2023-11-09', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1389, 251, 'Lodgepole Travel Center Castle Rock', 'Castle Rock', 'CO', 'I-25', 'C', '2024-02-22', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1391, 252, 'Lodgepole Travel Center Adair', 'Adair', 'IA', 'I-80', 'C', '2024-06-13', '2024-09-30');
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1394, 253, 'Lodgepole Travel Center Council Bluffs', 'Council Bluffs', 'IA', 'I-80', 'C', '2024-10-28', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1397, 254, 'Lodgepole Travel Center Watertown', 'Watertown', 'SD', 'I-29', 'C', '2025-02-21', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1401, 255, 'Lodgepole Travel Center Lamar', 'Lamar', 'CO', 'US-287', 'C', '2026-03-16', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1403, 256, 'Lodgepole Travel Center Glenrock', 'Glenrock', 'WY', 'I-25', 'C', '2026-07-01', NULL);
INSERT INTO core.site (site_id, site_no, site_name, city, state_code, highway, ownership_code, opened_date, closed_date) VALUES (1406, 257, 'Lodgepole Travel Center Brush', 'Brush', 'CO', 'I-76', 'C', '2026-09-14', NULL);

INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (11, 'ULSD2', 'Diesel No. 2, ultra-low sulfur', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (12, 'ULSDR', 'Diesel No. 2, dyed (reefer)', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (13, 'ULSDW', 'Diesel, winter blend', 'DIESEL');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (21, 'DEFB', 'Diesel exhaust fluid, bulk at pump', 'DEF');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (31, 'UNL87', 'Unleaded regular, 87 octane', 'GASOLINE');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (32, 'UNL91', 'Unleaded premium, 91 octane', 'GASOLINE');
INSERT INTO core.product (product_id, product_code, product_name, product_class_code) VALUES (33, 'E15', 'Unleaded E15, 88 octane', 'GASOLINE');

INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2207, '004418', 'Julie', 'Pierce', 'Director, Fleet Sales');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2291, '005102', 'Beverly', 'Reynolds', 'Manager, Fleet Pricing Desk');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2345, '006377', 'Jacob', 'Miller', 'Fleet Account Executive');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2388, '007015', 'Sophia', 'Ward', 'Fleet Account Executive');
INSERT INTO core.employee (employee_id, employee_no, first_name, last_name, job_title) VALUES (2519, '009248', 'Alejandra', 'Allen', 'Fleet Account Executive');

INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50021, '004330', 'Platte Bend Refrigerated Inc', 'FLT', NULL, 'Lexington', 'NE', '2012-02-29', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50026, '004423', 'Pumpkin Creek Livestock Hauling LLC', 'FLT', NULL, 'Bridgeport', 'NE', '2012-05-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50031, '004730', 'Dismal River Transport Co', 'FLT', NULL, 'North Platte', 'NE', '2012-07-11', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50041, '005024', 'Niobrara Grain Haulers', 'FLT', NULL, 'Valentine', 'NE', '2012-10-08', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50046, '005132', 'Crow Butte Logistics', 'FLT', NULL, 'Chadron', 'NE', '2012-12-14', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50056, '005292', 'North Table Carriers Inc', 'FLT', NULL, 'Wheatland', 'WY', '2013-01-14', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50060, '005440', 'Republican Valley Freight', 'FLT', NULL, 'McCook', 'NE', '2013-04-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50068, '005567', 'Box Elder Tank Lines', 'FLT', NULL, 'Sterling', 'CO', '2013-07-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50075, '005702', 'Smoky Valley Motor Freight', 'FLT', NULL, 'Salina', 'KS', '2013-09-05', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50082, '005820', 'Medicine Bow Heavy Haul', 'FLT', NULL, 'Casper', 'WY', '2013-11-12', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50092, '006004', 'Loess Hills Express Inc', 'FLT', NULL, 'Council Bluffs', 'IA', '2014-01-24', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50094, '006204', 'Tongue River Oilfield Services', 'FLT', NULL, 'Sheridan', 'WY', '2014-04-22', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50102, '006366', 'Frenchman Creek Feeders', 'FLT', NULL, 'Imperial', 'NE', '2014-07-26', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50108, '006656', 'Big Dry Transport', 'FLT', NULL, 'Miles City', 'MT', '2014-10-01', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50118, '006859', 'Cimarron Bend Trucking', 'FLT', NULL, 'Liberal', 'KS', '2014-12-26', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50122, '007131', 'Sawlog Flatbed LLC', 'FLT', NULL, 'Dodge City', 'KS', '2015-03-25', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50129, '007429', 'Arikaree Cattle Transport', 'FLT', NULL, 'Wray', 'CO', '2015-06-02', NULL);
INSERT INTO core.customer (customer_id, customer_no, customer_name, customer_type_code, parent_customer_id, city, state_code, opened_date, closed_date) VALUES (50141, '007683', 'Whetstone Milk Haulers', 'FLT', NULL, 'Brookings', 'SD', '2015-07-09', NULL);

… (the rest is in the original file)
```

## fleet\_agreement\_requirements.docx

[Open the file](inputs/fleet_agreement_requirements.docx) · Word document, 39 KB

#### Fleet Agreements: what the screen, the feed and billing need

Lodgepole Travel Centers, Business Systems. Samantha Diaz. Version 1.2, November 6, 2026. Reviewed with Beverly Reynolds (pricing desk), Julie Pierce (fleet sales) and Jorge Abernathy (applications).

##### 1. Where things stand

The fleet pricing desk keeps every fleet discount deal in one workbook, fleet_discounts.xlsx. Each night somebody on the desk keys the changes into the pump controllers by hand. Billing calls the desk when a fleet disputes an invoice. The new Fleet Agreements application replaces the workbook. It goes live January 4, 2027.

There are 67 agreements on file today. The desk adds 40 to 50 a year, with one to ten discount rows on each. About a dozen people will use the screen.

##### 2. How fleet pricing works

**R1.** An agreement belongs to one fleet account. An account never has two agreements in force on the same day.

**R2.** An agreement with no end date runs until somebody cancels it. Cancelling means putting in an end date.

**R3.** An agreement counts once it has been approved. We keep who approved it and the date it was signed. An agreement that is still waiting can be on file, but it prices nothing.

**R4.** Some accounts are terminals or divisions of a parent account. If the terminal has its own agreement in force that day, that agreement is all it gets. If it has none in force, it gets the parent’s. The two are never mixed.

**R5.** Each discount row on an agreement covers one product at one of three scopes: every store, a site group, or a single store. When more than one row fits, the single store wins, then the site group, then every store.

**R6.** Site groups overlap. Each group has a rank, and no two groups share one. When a fleet has rows for two groups that both hold the store, the group with the lower rank number wins.

**R7.** Stores come and go from groups. What counts is who was in the group on the day in question.

**R8.** A row prices a product in one of three ways: cents off posted retail, cents over cost, or the better of the two. A fourth kind of row says the fleet gets no discount at that location. It wins or loses by the same scope rules as any other row. A new way of pricing is likely in 2027.

**R9.** Some agreements have volume tiers. The gallon thresholds sit on the agreement and the rates sit on each discount row. The workbook has room for three tiers because that is what fits. Sophia has a fleet asking for five.

**R10.** On a tiered agreement, a row can carry fewer rates than there are tiers. The fleet then gets the highest tier on the row that does not pass the tier it is on.

**R11.** The desk posts each tiered fleet’s tier early in the month from last month’s gallons. The posted tier holds from that day until the next posting. Before the first posting the fleet is on tier 1. The desk sometimes leaves a fleet on a tier its gallons did not earn, so the posted tier is kept as posted, along with the gallons and the reason.

**R12.** Rates are never typed over. The desk ends the old row and adds a new one. A row cannot run past its agreement at either end. If an agreement ends early, its rows stop with it.

**R13.** Fleet discounts are honored at company stores only. Some franchise stores are in the groups because the desk prints its site map from them.

**R14.** A store has to be open, and the account has to be open, on the day in question.

##### 3. What has to come out

**A. Nightly feed.** Today’s discounts for the pump controllers: one row for each fleet account, store and product that has a discount. Combinations with no discount, including the “no discount here” rows, are left out. The controllers ignore products a store does not sell, so do not worry about those.

| Field         | What it holds                                                                                   |
|---------------|-------------------------------------------------------------------------------------------------|
| customer_no   | Account number, six digits. A terminal on its parent’s agreement goes out under its own number. |
| site_no       | Store number                                                                                    |
| product_code  | From core.product                                                                               |
| discount_type | RM = off retail, CP = over cost, BO = better of                                                 |
| retail_minus  | Dollars per gallon off posted retail. Empty for CP.                                             |
| cost_plus     | Dollars per gallon over cost. Empty for RM.                                                     |
| agreement_no  | The agreement the price came from                                                               |
| tier_no       | The tier the fleet is on. 1 if the agreement has no tiers.                                      |

**B. Any-day lookup.** Billing gives an account, a store, a product and a date, and gets back the same fields the feed would have carried that day. When the winning row is a “no discount here” row, the lookup should say so rather than come back empty, so billing can tell it from a fleet that has nothing at that store. The same rules have to drive A and B, so the two can never disagree. Billing goes back to June 1, 2026 and no further.

**C. Renewal list.** Approved agreements that end in the next 60 days, counting today and the 60th day, where the account is open and has no later agreement on file. A later agreement counts whether or not it has been approved. Show agreement number, account number and name, rep, end date and days left. House accounts have no rep.

The screen itself reads and writes the tables. It shows an agreement with its tiers and its rows, current and past, with who keyed each row and when, as the workbook does now. The desk maintains site groups and posts tiers from the same screen.

##### 4. Lookups Beverly worked by hand

| Account                              | Store          | Product | Date      | Answer                                                                      |
|--------------------------------------|----------------|---------|-----------|-----------------------------------------------------------------------------|
| 013881 Platte Bend, Fort Morgan      | 103 Kimball    | Diesel  | 11/9/2026 | Better of 49 off retail or 7.5 over cost. FA-25-017 (the parent’s), tier 2. |
| 004730 Dismal River                  | 101 Sidney     | Diesel  | 11/9/2026 | 7 over cost. FA-25-029, tier 2. HOME beats I80W.                            |
| 014218 Big Sioux Package, Rapid City | 135 Rapid City | Diesel  | 9/14/2026 | No discount here. FA-25-035 (the parent’s).                                 |
| 014036 Smoky Valley, Western Slope   | 172 Limon      | Diesel  | 7/15/2026 | 42 off retail. FA-25-025, its own agreement.                                |

##### 5. Not part of this

Posted retail prices and daily cost stay in the pricing system. The controllers work out the pump price themselves. Invoices stay in billing. User sign-on and who may approve what are handled in the application.

## fleet\_discounts.xlsx

[Open the file](inputs/fleet_discounts.xlsx) · Excel workbook, 30 KB

**Sheet: Agreements**

| Agmt # | Acct # | Fleet | Rep | Signed | Start | End | T2 at (gal/mo) | T3 at (gal/mo) | Appr | Replaces | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FA-23-031 | 13480 | Mitchell Pass Ready Mix | HSE | 3/10/23 | 4/1/23 | evergreen |   |   | BR |   |   |
| FA-23-032 | 6366 | Frenchman Creek Feeders | HSE | 9/15/23 | 10/1/23 | evergreen |   |   | BR |   |   |
| FA-24-012 | 10851 | Spanish Peaks Moving | JM | 3/15/24 | 4/1/24 | 2026-03-31 |   |   | BR |   | acct closed |
| FA-24-013 | 5024 | Niobrara Grain Haulers | AA | 4/12/24 | 5/1/24 | evergreen |   |   | JP |   | runs till somebody cancels |
| FA-24-016 | 7429 | Arikaree Cattle Transport | JM | 8/8/24 | 9/1/24 | evergreen |   |   | BR |   |   |
| FA-24-018 | 8694 | Western Trails Charter Coach | HSE | 8/8/24 | 8/15/24 | evergreen |   |   | JP |   |   |
| FA-24-019 | 9561 | Prairie Dog Courier | AA | 10/25/24 | 11/1/24 | 2026-08-31 |   |   | BR |   | sold to a competitor, ended early |
| FA-25-003 | 4423 | Pumpkin Creek Livestock Hauling LLC | JM | 2024-12-12 | 2025-01-01 | 2025-12-31 |   |   | JP |   |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | SW | 2024-12-20 | 2025-01-01 | 2026-12-31 | 80000 | 160000 | JP |   |   |
| FA-25-007 | 13245 | High Line Courier | JM | 2024-12-27 | 2025-01-15 |   |   |   | BR |   |   |
| FA-25-010 | 8479 | Lonetree Building Supply | JM | 2025-01-10 | 2025-02-01 |   |   |   | BR |   |   |
| FA-25-011 | 5292 | North Table Carriers Inc | JM | 2025-02-21 | 2025-03-01 | 2026-02-28 |   |   | BR |   |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | JM | 2025-03-19 | 2025-04-01 | 2027-03-31 | 50000 | 100000 | JP |   |   |
| FA-25-013 | 11863 | Antelope Hills Energy Services | AA | 2025-04-11 | 2025-05-01 |   |   |   | BR |   |   |
| FA-25-014 | 10696 | Purgatoire Freight Systems | JM | 2025-05-16 | 2025-06-01 | 2026-05-31 |   |   | BR |   |   |
| FA-25-015 | 6656 | Big Dry Transport | JM | 2025-05-22 | 2025-06-01 | 2026-05-31 |   |   | JP |   |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | SW | 2025-06-06 | 2025-07-01 | 2027-06-30 | 60000 | 120000 | JP |   | 2 yr. Covers the terminals too unless they have their own |
| FA-25-020 | 9762 | Bitter Creek Hauling | JM | 2025-06-17 | 2025-07-01 | 2026-06-30 |   |   | BR |   |   |
| FA-25-023 | 9665 | Sweetwater Crude Transport | JM | 2025-07-07 | 2025-08-01 | 2027-07-31 | 45000 | 90000 | JP |   |   |
| FA-25-025 | 14036 | Smoky Valley Motor Freight - Western Slope | AA | 2025-07-25 | 2025-08-01 | 2026-07-31 |   |   | BR |   | goes back on the Salina deal when this runs out |
| FA-25-026 | 12735 | Floyd River Pork Haulers | SW | 2025-07-25 | 2025-08-01 | 2026-07-31 |   |   | BR |   |   |
| FA-25-027 | 5820 | Medicine Bow Heavy Haul | JM | 2025-08-19 | 2025-09-01 | 2026-08-31 |   |   | BR |   |   |
| FA-25-028 | 8918 | Sugar Valley Beet Haulers | JM | 2025-08-21 | 2025-09-01 | 2026-02-28 |   |   | JP |   | campaign only |
| FA-25-029 | 4730 | Dismal River Transport Co | JM | 2025-09-01 | 2025-10-01 | 2027-09-30 | 40000 | 90000 | JP |   |   |
| FA-25-032 | 11628 | Grand Prairie Auto Transport | AA | 2025-09-12 | 2025-10-01 | 2026-09-30 |   |   | BR |   |   |
| FA-25-033 | 13372 | Cache Fork Beverage | JM | 2025-09-18 | 2025-10-01 | 2026-09-30 |   |   | BR |   |   |
| FA-25-035 | 12483 | Big Sioux Package Co | SW | 2025-10-10 | 2025-11-01 | 2027-10-31 | 60000 | 110000 | JP |   |   |
| FA-25-037 | 7683 | Whetstone Milk Haulers | SW | 2025-10-23 | 2025-11-01 | 2026-10-31 |   |   | BR |   |   |
| FA-25-040 | 5132 | Crow Butte Logistics | JM | 2025-11-06 | 2025-12-01 | 2026-11-30 |   |   | BR |   |   |
| FA-25-043 | 10292 | Wasatch Foods Distribution | JM | 2025-11-06 | 2025-12-01 | 2026-11-30 |   |   | JP |   |   |
| FA-25-046 | 8199 | Walnut Creek Grain Transport | AA | 2025-11-14 | 2025-12-01 | 2026-11-30 |   |   | BR |   |   |
| FA-26-002 | 4423 | Pumpkin Creek Livestock Hauling LLC | JM | 2025-12-05 | 2026-01-01 | 2026-12-31 |   |   | BR | FA-25-003 |   |
| FA-26-003 | 7131 | Sawlog Flatbed LLC | AA | 2025-12-09 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-004 | 12923 | Raccoon River Dedicated | SW | 2025-12-12 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-005 | 9361 | Big Blue Van &amp; Storage | SW | 2025-12-15 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-006 | 10500 | Sand Wash Drilling Fluids | JM | 2025-12-17 | 2026-01-01 | 2026-12-31 |   |   | JP |   |   |
| FA-26-007 | 5702 | Smoky Valley Motor Freight | AA | 2025-12-19 | 2026-01-01 | 2027-12-31 | 75000 | 150000 | JP |   |   |
| FA-26-008 | 11058 | Saline River Steel Haulers | AA | 2025-12-19 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-011 | 5440 | Republican Valley Freight | AA | 2025-12-23 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-014 | 14200 | Loess Hills Express - Dedicated | SW | 2025-12-26 | 2026-01-01 | 2026-12-31 |   |   | BR |   |   |
| FA-26-017 | 14286 | Box Elder Tank Lines - Crude | JM | 2026-01-07 | 2026-02-01 | 2027-01-31 |   |   | BR |   |   |
| FA-26-018 | 12086 | Beaver Flat Produce | AA | 2026-01-08 | 2026-02-01 | 2027-01-31 |   |   | BR |   |   |
| FA-26-019 | 6204 | Tongue River Oilfield Services | JM | 2026-01-15 | 2026-02-01 | 2027-01-31 |   |   | BR |   |   |
| FA-26-022 | 10054 | Uinta Reefer Lines | JM | 2026-01-26 | 2026-02-01 | 2027-01-31 | 50000 |   | JP |   |   |
| FA-26-023 | 5292 | North Table Carriers Inc | JM | 2026-02-13 | 2026-03-01 | 2027-02-28 |   |   | JP | FA-25-011 |   |
| FA-26-024 | 9094 | Elkhorn Poultry Express | SW | 2026-02-16 | 2026-03-01 | 2028-02-29 | 35000 |   | JP |   |   |
| FA-26-027 | 12378 | Yellowstone Breaks Lumber | JM | 2026-03-16 | 2026-04-01 | 2027-03-31 |   |   | BR |   |   |
| FA-26-030 | 13937 | Platte Bend Refrigerated - Council Bluffs | SW | 2026-03-17 | 2026-04-01 | 2027-03-31 |   |   | JP |   | own deal, not on the Lexington agreement |
| FA-26-031 | 7909 | Bear Butte Carriers | SW | 2026-03-26 | 2026-04-01 | 2027-03-31 |   |   | BR |   |   |
| FA-26-033 | 6859 | Cimarron Bend Trucking | AA | 2026-04-03 | 2026-05-01 | 2027-04-30 | 30000 |   | JP |   |   |
| FA-26-034 | 11324 | Nodaway Valley Express | AA | 2026-04-10 | 2026-05-01 | 2027-04-30 |   |   | BR |   |   |
| FA-26-035 | 13640 | Lawrence Fork Custom Harvest | JM | 2026-05-01 | 2026-05-15 | 2026-11-30 |   |   | BR |   | harvest run, TX to MT |
| FA-26-036 | 10696 | Purgatoire Freight Systems | JM | 2026-05-08 | 2026-06-01 | 2027-05-31 |   |   | BR | FA-25-014 |   |
| FA-26-037 | 6656 | Big Dry Transport | JM | 2026-05-15 | 2026-06-01 | 2027-05-31 |   |   | BR | FA-25-015 |   |
| FA-26-040 | 13108 | Skunk River Bulk | SW | 2026-05-22 | 2026-06-01 | 2027-05-31 |   |   | BR |   |   |
| FA-26-041 | 9762 | Bitter Creek Hauling | JM | 2026-06-19 | 2026-07-01 | 2027-06-30 |   |   | BR | FA-25-020 |   |
| FA-26-043 | 12735 | Floyd River Pork Haulers | SW | 2026-07-03 | 2026-08-01 | 2027-07-31 |   |   | BR | FA-25-026 |   |
| FA-26-045 | 8918 | Sugar Valley Beet Haulers | JM | 2026-08-07 | 2026-09-01 | 2027-02-28 |   |   | JP | FA-25-028 | campaign only |
| FA-26-046 | 5820 | Medicine Bow Heavy Haul | JM | 2026-08-24 | 2026-09-01 | 2027-08-31 |   |   | JP | FA-25-027 |   |

… (8 more rows in the original file)

**Sheet: Discounts**

| Agmt # | Acct # | Fleet | Product | Where | T1 | T2 | T3 | From | To | By | Keyed | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FA-23-031 | 13480 | Mitchell Pass Ready Mix | DSL | HOME | -24 |   |   |   | 2024-12-31 | BR | 2023-03-10 |   |
| FA-23-031 | 13480 | Mitchell Pass Ready Mix | DSL | HOME | -27 |   |   | 2025-01-01 |   | BR | 2024-12-27 |   |
| FA-23-031 | 13480 | Mitchell Pass Ready Mix | DSL | 104 | -32 |   |   | 2025-01-01 |   | BR | 2024-12-26 |   |
| FA-23-032 | 6366 | Frenchman Creek Feeders | DSL | 102 | -30 |   |   |   |   | BR | 2023-09-15 |   |
| FA-23-032 | 6366 | Frenchman Creek Feeders | DSL | 228 | -30 |   |   |   |   | BR | 2023-09-15 |   |
| FA-23-032 | 6366 | Frenchman Creek Feeders | DSL | 242 | -27.5 |   |   | 2025-06-01 |   | JP | 2025-05-27 |   |
| FA-24-012 | 10851 | Spanish Peaks Moving | DSL | FRNT | -20 |   |   |   |   | BR | 2024-03-15 |   |
| FA-24-013 | 5024 | Niobrara Grain Haulers | DSL | ALL | -25 |   |   |   | 2025-12-31 | BR | 2024-04-12 |   |
| FA-24-013 | 5024 | Niobrara Grain Haulers | DSL | ALL | -28 |   |   | 2026-01-01 |   | BR | 2025-12-31 |   |
| FA-24-013 | 5024 | Niobrara Grain Haulers | DSL | DAK | -31 |   |   |   |   | BR | 2024-04-12 |   |
| FA-24-013 | 5024 | Niobrara Grain Haulers | DSL | 136 | -36 |   |   |   |   | BR | 2024-04-12 |   |
| FA-24-016 | 7429 | Arikaree Cattle Transport | #2 | ALL | -26 |   |   |   |   | BR | 2024-08-09 |   |
| FA-24-016 | 7429 | Arikaree Cattle Transport | #2 | I70 | -32 |   |   |   |   | BR | 2024-08-08 |   |
| FA-24-016 | 7429 | Arikaree Cattle Transport | DSL | HOME | -33 |   |   | 2026-04-01 |   | BR | 2026-03-26 |   |
| FA-24-018 | 8694 | Western Trails Charter Coach | DSL | ALL | -24 |   |   |   |   | JP | 2024-08-08 |   |
| FA-24-018 | 8694 | Western Trails Charter Coach | DSL | HOME | -30 |   |   |   |   | JP | 2024-08-08 |   |
| FA-24-018 | 8694 | Western Trails Charter Coach | UNL | HOME | -7 |   |   |   |   | BR | 2024-08-09 |   |
| FA-24-019 | 9561 | Prairie Dog Courier | DSL | I70 | -26 |   |   |   |   | BR | 2024-10-25 |   |
| FA-24-019 | 9561 | Prairie Dog Courier | UNL | I70 | -8 |   |   |   |   | BR | 2024-10-25 |   |
| FA-25-003 | 4423 | Pumpkin Creek Livestock Hauling LLC | #2 | ALL | -30 |   |   |   |   | BR | 2024-12-12 |   |
| FA-25-003 | 4423 | Pumpkin Creek Livestock Hauling LLC | #2 | HOME | -36 |   |   |   |   | BR | 2024-12-13 |   |
| FA-25-003 | 4423 | Pumpkin Creek Livestock Hauling LLC | DEF | ALL | -25 |   |   |   |   | BR | 2024-12-13 |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | DSL | ALL | -37 | -41 | -45 |   |   | BR | 2024-12-20 |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | DSL | I80E | -46/+8 | -49/+7 | -52/+6 |   |   | BR | 2024-12-20 |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | RFR | ALL | -30 | -32 | -34 |   |   | BR | 2024-12-20 |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | DEF | ALL | -36 |   |   |   |   | BR | 2024-12-20 |   |
| FA-25-004 | 6004 | Loess Hills Express Inc | DSL | DAK | -42 | -45 | -48 | 2026-03-01 |   | BR | 2026-02-23 |   |
| FA-25-007 | 13245 | High Line Courier | UNL | FRNT | -9 |   |   |   |   | BR | 2024-12-27 |   |
| FA-25-007 | 13245 | High Line Courier | DSL | FRNT | -25 |   |   |   | 2026-04-30 | JP | 2024-12-27 |   |
| FA-25-007 | 13245 | High Line Courier | DSL | FRNT | -27 |   |   | 2026-05-01 |   | BR | 2026-04-24 |   |
| FA-25-010 | 8479 | Lonetree Building Supply | DSL | FRNT | -22 |   |   |   |   | JP | 2025-01-10 |   |
| FA-25-010 | 8479 | Lonetree Building Supply | UNL | FRNT | -8 |   |   |   |   | BR | 2025-01-10 |   |
| FA-25-011 | 5292 | North Table Carriers Inc | DSL | ALL | -31 |   |   |   |   | BR | 2025-02-21 |   |
| FA-25-011 | 5292 | North Table Carriers Inc | DSL | FRNT | -35 |   |   |   |   | BR | 2025-02-21 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DSL | ALL | -36 | -39 | -42 |   |   | BR | 2025-03-20 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DSL | FRNT | +8.5 | +7.75 | +7 |   |   | BR | 2025-03-19 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DSL | I80W | +9 | +8 | +7 |   | 2026-08-31 | BR | 2025-03-21 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DSL | I80W | +8.5 | +7.5 | +6.5 | 2026-09-01 |   | BR | 2026-08-28 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DEF | ALL | -32 |   |   |   |   | BR | 2025-03-19 |   |
| FA-25-012 | 5567 | Box Elder Tank Lines | DSL | 107 | +5 | +4.5 | +4 |   |   | BR | 2025-03-19 |   |
| FA-25-013 | 11863 | Antelope Hills Energy Services | DSL/RFR | SOPL | -29 |   |   |   |   | BR | 2025-04-11 |   |
| FA-25-013 | 11863 | Antelope Hills Energy Services | UNL | SOPL | -6 |   |   |   |   | BR | 2025-04-11 |   |
| FA-25-014 | 10696 | Purgatoire Freight Systems | DSL | FRNT | -36 |   |   |   |   | BR | 2025-05-16 |   |
| FA-25-014 | 10696 | Purgatoire Freight Systems | DSL | ALL | -30 |   |   |   |   | BR | 2025-05-16 |   |
| FA-25-015 | 6656 | Big Dry Transport | DSL | ALL | -28 |   |   |   |   | BR | 2025-05-23 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | ALL | -38 | -42 | -46 |   |   | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | RFR | ALL | -30 | -33 | -36 |   |   | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | I80W | -44/+9 | -47/+8 | -50/+7 |   | 2026-05-31 | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | I80W | -46/+8.5 | -49/+7.5 | -52/+6.5 | 2026-06-01 |   | BR | 2026-05-26 | reworked after the spring bid |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | I80E | -44/+9 | -47/+8 | -50/+7 |   |   | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | RFR | I80E | -34 | -37 | -40 |   |   | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DEF | ALL | -35 |   |   |   |   | BR | 2025-06-06 |   |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | 183 | +5.5 | +5 | +4.5 |   |   | BR | 2025-06-06 | home yard |
| FA-25-017 | 4330 | Platte Bend Refrigerated Inc | DSL | 212 | N/D |   |   | 2026-02-01 |   | JP | 2026-01-28 |   |
| FA-25-020 | 9762 | Bitter Creek Hauling | DSL | I80W | -33 |   |   |   |   | BR | 2025-06-18 |   |
| FA-25-023 | 9665 | Sweetwater Crude Transport | DSL | ALL | -34 | -37 | -40 |   |   | BR | 2025-07-07 |   |
| FA-25-023 | 9665 | Sweetwater Crude Transport | DSL | I80W | +8 | +7 | +6 |   |   | BR | 2025-07-08 |   |
| FA-25-023 | 9665 | Sweetwater Crude Transport | DSL | PRB | +8.5 | +7.5 | +6.5 |   |   | BR | 2025-07-08 |   |
| FA-25-023 | 9665 | Sweetwater Crude Transport | DEF | ALL | -32 |   |   |   |   | BR | 2025-07-08 |   |

… (175 more rows in the original file)

**Sheet: Groups**

| Group | Rank | What it is | Set up |
|---|---|---|---|
| HOME | 1 | Panhandle home stores | 2019-01-01 |
| FRNT | 2 | Front Range, I-25 Colorado and Cheyenne | 2021-04-01 |
| PRB | 3 | Powder River Basin and Casper | 2022-09-01 |
| I80W | 4 | I-80 west, North Platte to Salt Lake City | 2019-01-01 |
| I80E | 5 | I-80 east, Gothenburg to Davenport | 2019-01-01 |
| I70 | 6 | I-70, Kingdom City to Salina UT | 2020-02-01 |
| DAK | 7 | I-29 and I-90 Dakotas and Siouxland | 2023-05-01 |
| SOPL | 8 | Southern plains, KS and OK off-interstate | 2024-03-01 |

**Sheet: Group Sites**

| Group | Site # | Site | From | To |
|---|---|---|---|---|
| HOME | 101 | Sidney, NE | 2019-01-01 |   |
| HOME | 103 | Kimball, NE | 2019-01-01 |   |
| HOME | 104 | Scottsbluff, NE | 2019-01-01 |   |
| HOME | 108 | Alliance, NE | 2019-01-01 |   |
| HOME | 110 | Torrington, WY | 2019-01-01 |   |
| HOME | 179 | Chadron, NE | 2019-01-01 |   |
| HOME | 228 | Big Springs, NE | 2026-08-03 |   |
| HOME | 243 | Bridgeport, NE | 2021-11-17 |   |
| FRNT | 106 | Cheyenne, WY | 2021-04-01 |   |
| FRNT | 162 | Fountain, CO | 2021-04-01 |   |
| FRNT | 184 | Wellington, CO | 2021-04-01 |   |
| FRNT | 198 | Pueblo, CO | 2021-04-01 |   |
| FRNT | 205 | Loveland, CO | 2021-04-01 |   |
| FRNT | 209 | Walsenburg, CO | 2021-04-01 |   |
| FRNT | 212 | Wheat Ridge, CO | 2021-04-01 |   |
| FRNT | 217 | Trinidad, CO | 2021-04-01 |   |
| FRNT | 231 | Commerce City, CO | 2021-04-01 |   |
| FRNT | 251 | Castle Rock, CO | 2024-02-22 |   |
| PRB | 129 | Douglas, WY | 2022-09-01 |   |
| PRB | 149 | Sheridan, WY | 2022-09-01 |   |
| PRB | 157 | Wheatland, WY | 2022-09-01 | 2026-06-30 |
| PRB | 170 | Casper, WY | 2022-09-01 |   |
| PRB | 171 | Gillette, WY | 2022-09-01 |   |
| PRB | 218 | Buffalo, WY | 2022-09-01 |   |
| PRB | 240 | Moorcroft, WY | 2022-09-01 |   |
| PRB | 256 | Glenrock, WY | 2026-07-01 |   |
| I80W | 101 | Sidney, NE | 2019-01-01 |   |
| I80W | 102 | Ogallala, NE | 2019-01-01 |   |
| I80W | 103 | Kimball, NE | 2019-01-01 |   |
| I80W | 105 | North Platte, NE | 2019-01-01 |   |
| I80W | 106 | Cheyenne, WY | 2019-01-01 |   |
| I80W | 113 | Wamsutter, WY | 2019-01-01 |   |
| I80W | 115 | Rawlins, WY | 2019-01-01 |   |
| I80W | 128 | Evanston, WY | 2019-01-01 |   |
| I80W | 145 | Paxton, NE | 2019-01-01 |   |
| I80W | 151 | Pine Bluffs, WY | 2019-01-01 |   |
| I80W | 195 | Green River, WY | 2019-01-01 |   |
| I80W | 200 | Laramie, WY | 2019-01-01 |   |
| I80W | 210 | Rock Springs, WY | 2019-01-01 |   |
| I80W | 211 | Salt Lake City, UT | 2019-01-01 |   |
| I80W | 228 | Big Springs, NE | 2019-01-01 |   |
| I80E | 109 | Kearney, NE | 2019-01-01 |   |
| I80E | 125 | Williamsburg, IA | 2019-01-01 |   |
| I80E | 139 | Cozad, NE | 2019-01-01 |   |
| I80E | 143 | Gretna, NE | 2019-01-01 |   |
| I80E | 150 | Newton, IA | 2019-01-01 |   |
| I80E | 153 | Aurora, NE | 2019-01-01 |   |
| I80E | 154 | Gothenburg, NE | 2019-01-01 |   |
| I80E | 156 | Stuart, IA | 2019-01-01 |   |
| I80E | 167 | Lincoln, NE | 2019-01-01 |   |
| I80E | 173 | Omaha, NE | 2019-01-01 |   |
| I80E | 180 | Altoona, IA | 2019-01-01 |   |
| I80E | 181 | Greenwood, NE | 2019-01-01 | 2026-08-31 |
| I80E | 183 | Lexington, NE | 2019-01-01 |   |
| I80E | 188 | Davenport, IA | 2019-01-01 |   |
| I80E | 220 | Grand Island, NE | 2019-01-01 |   |
| I80E | 232 | Avoca, IA | 2019-01-01 |   |
| I80E | 236 | York, NE | 2019-06-27 |   |
| I80E | 249 | Grinnell, IA | 2023-07-03 |   |

… (48 more rows in the original file)

**Sheet: Tier Log**

| Posted | Agmt # | Fleet | Gallons for | Gallons | Tier | By | Notes |
|---|---|---|---|---|---|---|---|
| 2026-06-03 | FA-25-004 | Loess Hills Express Inc | May 2026 | 153436 | 2 | BR |   |
| 2026-06-03 | FA-25-012 | Box Elder Tank Lines | May 2026 | 108839 | 3 | BR |   |
| 2026-06-03 | FA-25-017 | Platte Bend Refrigerated Inc | May 2026 | 113048 | 2 | BR |   |
| 2026-06-03 | FA-25-023 | Sweetwater Crude Transport | May 2026 | 55597 | 2 | BR |   |
| 2026-06-03 | FA-25-029 | Dismal River Transport Co | May 2026 | 72179 | 2 | BR |   |
| 2026-06-03 | FA-25-035 | Big Sioux Package Co | May 2026 | 104438 | 2 | BR |   |
| 2026-06-03 | FA-26-007 | Smoky Valley Motor Freight | May 2026 | 149186 | 2 | BR |   |
| 2026-06-03 | FA-26-022 | Uinta Reefer Lines | May 2026 | 48564 | 1 | JP |   |
| 2026-06-03 | FA-26-024 | Elkhorn Poultry Express | May 2026 | 34931 | 1 | BR |   |
| 2026-06-03 | FA-26-033 | Cimarron Bend Trucking | May 2026 | 26741 | 1 | BR |   |
| 2026-07-06 | FA-25-004 | Loess Hills Express Inc | Jun 2026 | 132082 | 2 | BR |   |
| 2026-07-06 | FA-25-012 | Box Elder Tank Lines | Jun 2026 | 92792 | 2 | BR |   |
| 2026-07-06 | FA-25-017 | Platte Bend Refrigerated Inc | Jun 2026 | 100169 | 2 | JP |   |
| 2026-07-06 | FA-25-023 | Sweetwater Crude Transport | Jun 2026 | 56683 | 2 | BR |   |
| 2026-07-06 | FA-25-029 | Dismal River Transport Co | Jun 2026 | 70822 | 2 | BR |   |
| 2026-07-06 | FA-25-035 | Big Sioux Package Co | Jun 2026 | 105504 | 2 | BR |   |
| 2026-07-06 | FA-26-007 | Smoky Valley Motor Freight | Jun 2026 | 166757 | 3 | BR |   |
| 2026-07-06 | FA-26-022 | Uinta Reefer Lines | Jun 2026 | 50907 | 2 | BR |   |
| 2026-07-06 | FA-26-024 | Elkhorn Poultry Express | Jun 2026 | 32751 | 1 | BR |   |
| 2026-07-06 | FA-26-033 | Cimarron Bend Trucking | Jun 2026 | 30048 | 2 | JP |   |
| 2026-08-04 | FA-25-004 | Loess Hills Express Inc | Jul 2026 | 170872 | 3 | BR |   |
| 2026-08-04 | FA-25-012 | Box Elder Tank Lines | Jul 2026 | 91631 | 2 | BR |   |
| 2026-08-04 | FA-25-017 | Platte Bend Refrigerated Inc | Jul 2026 | 122981 | 3 | BR |   |
| 2026-08-04 | FA-25-023 | Sweetwater Crude Transport | Jul 2026 | 56002 | 2 | BR |   |
| 2026-08-04 | FA-25-029 | Dismal River Transport Co | Jul 2026 | 76255 | 2 | JP |   |
| 2026-08-04 | FA-25-035 | Big Sioux Package Co | Jul 2026 | 114127 | 3 | BR |   |
| 2026-08-04 | FA-26-007 | Smoky Valley Motor Freight | Jul 2026 | 172749 | 3 | BR |   |
| 2026-08-04 | FA-26-022 | Uinta Reefer Lines | Jul 2026 | 44827 | 1 | BR |   |
| 2026-08-04 | FA-26-024 | Elkhorn Poultry Express | Jul 2026 | 39596 | 2 | BR |   |
| 2026-08-04 | FA-26-033 | Cimarron Bend Trucking | Jul 2026 | 35785 | 2 | JP |   |
| 2026-09-03 | FA-25-004 | Loess Hills Express Inc | Aug 2026 | 139256 | 2 | BR |   |
| 2026-09-03 | FA-25-012 | Box Elder Tank Lines | Aug 2026 | 87008 | 2 | BR |   |
| 2026-09-03 | FA-25-017 | Platte Bend Refrigerated Inc | Aug 2026 | 97929 | 2 | JP |   |
| 2026-09-03 | FA-25-023 | Sweetwater Crude Transport | Aug 2026 | 39848 | 2 | BR | kept on 2, rigs stacked for the month. JP ok |
| 2026-09-03 | FA-25-029 | Dismal River Transport Co | Aug 2026 | 76892 | 2 | BR |   |
| 2026-09-03 | FA-25-035 | Big Sioux Package Co | Aug 2026 | 119052 | 3 | BR |   |
| 2026-09-03 | FA-26-007 | Smoky Valley Motor Freight | Aug 2026 | 141002 | 2 | BR |   |
| 2026-09-03 | FA-26-022 | Uinta Reefer Lines | Aug 2026 | 51437 | 2 | JP |   |
| 2026-09-03 | FA-26-024 | Elkhorn Poultry Express | Aug 2026 | 38852 | 2 | JP |   |
| 2026-09-03 | FA-26-033 | Cimarron Bend Trucking | Aug 2026 | 33711 | 2 | JP |   |
| 2026-10-05 | FA-25-004 | Loess Hills Express Inc | Sep 2026 | 128708 | 2 | BR |   |
| 2026-10-05 | FA-25-012 | Box Elder Tank Lines | Sep 2026 | 104989 | 3 | BR |   |
| 2026-10-05 | FA-25-017 | Platte Bend Refrigerated Inc | Sep 2026 | 114700 | 2 | BR |   |
| 2026-10-05 | FA-25-023 | Sweetwater Crude Transport | Sep 2026 | 38114 | 2 | BR | kept on 2, rigs stacked for the month. JP ok |
| 2026-10-05 | FA-25-029 | Dismal River Transport Co | Sep 2026 | 81156 | 2 | BR |   |
| 2026-10-05 | FA-25-035 | Big Sioux Package Co | Sep 2026 | 93428 | 2 | BR |   |
| 2026-10-05 | FA-26-007 | Smoky Valley Motor Freight | Sep 2026 | 182907 | 3 | BR |   |
| 2026-10-05 | FA-26-022 | Uinta Reefer Lines | Sep 2026 | 40954 | 1 | BR |   |
| 2026-10-05 | FA-26-024 | Elkhorn Poultry Express | Sep 2026 | 37170 | 2 | BR |   |
| 2026-10-05 | FA-26-033 | Cimarron Bend Trucking | Sep 2026 | 33073 | 2 | BR |   |
| 2026-11-04 | FA-25-004 | Loess Hills Express Inc | Oct 2026 | 141527 | 2 | JP |   |
| 2026-11-04 | FA-25-012 | Box Elder Tank Lines | Oct 2026 | 100069 | 3 | BR |   |
| 2026-11-04 | FA-25-017 | Platte Bend Refrigerated Inc | Oct 2026 | 100284 | 2 | BR |   |
| 2026-11-04 | FA-25-023 | Sweetwater Crude Transport | Oct 2026 | 51874 | 2 | BR |   |
| 2026-11-04 | FA-25-029 | Dismal River Transport Co | Oct 2026 | 72354 | 2 | BR |   |
| 2026-11-04 | FA-25-035 | Big Sioux Package Co | Oct 2026 | 118014 | 3 | JP |   |
| 2026-11-04 | FA-26-007 | Smoky Valley Motor Freight | Oct 2026 | 168826 | 3 | BR |   |
| 2026-11-04 | FA-26-022 | Uinta Reefer Lines | Oct 2026 | 48730 | 2 | BR | close enough, BR ok |
| 2026-11-04 | FA-26-024 | Elkhorn Poultry Express | Oct 2026 | 40623 | 2 | BR |   |

… (1 more rows in the original file)

**Sheet: Legend**

| HOW TO READ THIS SHEET |   |
|---|---|
|   | Fleet pricing desk. B. Reynolds. Current through 11/9/2026. |
| RATES | All cents per gallon. |
| -38 | 38 cents off the posted retail price |
| +9 | 9 cents over our cost (rack + freight) |
| -44/+9 | Better of: they get whichever of the two works out cheaper at the pump that day |
| N/D | No discount at that location, even though a wider row would give them one |
| T1 / T2 / T3 | Rate at each volume tier. No tiers on the agreement = only T1 is filled in. If a tiered agreement has T2 and T3 blank on a row, the T1 rate holds at every tier. |
| PRODUCT |   |
| DSL | Clear diesel (ULSD2). "#2" on older rows is the same thing. |
| RFR | Dyed reefer diesel (ULSDR) |
| DEF | DEF at the pump (DEFB) |
| UNL | Regular unleaded (UNL87) |
| DSL/RFR | Same deal on both products |
| WHERE |   |
| ALL | Every store |
| group code | Every store on the Group Sites tab for that group |
| number | That one store |
| DATES | To and End are the last day it is good. |
| From blank | Starts with the agreement |
| To blank | Runs as long as the agreement does |
| End | "evergreen" or blank = runs until somebody cancels it |
| TIER LOG | Posted the first week of the month off last month's gallons (fleet plus its terminals). The tier holds from the day it is posted until the next posting. Starts with June 2026. Older months are in the binder. |
| INITIALS |   |
| BR | Beverly Reynolds |
| JP | Julie Pierce |
| JM | Jacob Miller |
| SW | Sophia Ward |
| AA | Alejandra Allen |
| HSE | House account, no rep |
