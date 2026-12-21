# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPASC\_DW\_Standard\_v2.0.docx

[Open the file](output/BPASC_DW_Standard_v2.0.docx) · Word document, 60 KB

For adoption by the Members’ Data Standards Working Group at its meeting of March 26, 2026. Replaces the Data Warehouse Naming Conventions, version 1.1, of August 16, 2021.

Contents

[1 Purpose and scope 2](#purpose-and-scope)

[2 Layers and schemas 2](#layers-and-schemas)

[3 Table names 3](#table-names)

[4 Column names 3](#column-names)

[5 Class words and data types 4](#class-words-and-data-types)

[6 Abbreviations 5](#abbreviations)

[7 Business terms 6](#business-terms)

[8 Keys, constraints and indexes 7](#keys-constraints-and-indexes)

[9 Dimension tables 8](#dimension-tables)

[10 Fact tables 9](#fact-tables)

[11 Bridge tables 9](#bridge-tables)

[12 History 10](#history)

[13 Load columns 11](#load-columns)

[14 Nulls and unknown values 11](#nulls-and-unknown-values)

[15 Summary tables and views in marts 12](#summary-tables-and-views-in-marts)

[16 Comments on tables and columns 13](#comments-on-tables-and-columns)

[17 Existing objects 13](#existing-objects)

[18 Exceptions and changes 15](#exceptions-and-changes)

[Annex A Checks before handing over 16](#checks-before-handing-over)

[Annex B Worked example 19](#worked-example)

[Annex C Short forms withdrawn 21](#short-forms-withdrawn)

#### Purpose and scope

1.  This standard sets how schemas, tables, views and columns in the shared warehouse are named, typed, designed and described, so that work by one builder can be read, joined and checked by another.

2.  It applies to everyone who creates objects in the warehouse: Cooperative staff, analysts at member organizations, and contractors.

3.  It takes effect on the day it is adopted and replaces version 1.1. New objects follow it from that day. Existing objects follow it at the June 2026 migration, as section 17 sets out.  D16

4.  It applies by layer as follows.

| **Layer**  | **Rules that apply**                                                         |
|------------|------------------------------------------------------------------------------|
| landing    | Section 2 only. Landing tables keep the names and types the source delivers. |
| core, mart | All sections.                                                                |
| work       | Section 2, and rules 3.1 and 3.2 for tables and columns.                     |

5.  Every numbered rule is binding. The letter D and a number after a rule give the decision of February 24, 2026 that it carries out. Rules without one were settled by the Cooperative at the group’s request.

6.  The companion workbook, BPASC_DW_Standard_v2.0_Workbook.xlsx, is part of this standard. It lists the approved abbreviations, the class words with their data types, and the new name of every table, view and column to be migrated. Where the two differ, this document governs.

7.  Who may see which data is settled elsewhere and is not part of this standard.

#### Layers and schemas

8.  The warehouse has four layers, each in its own schema or schemas.  D15

| **Layer** | **Schemas**                                                  | **Holds**                                                   | **Who creates objects**                  |
|-----------|--------------------------------------------------------------|-------------------------------------------------------------|------------------------------------------|
| landing   | landing_ticketing landing_fundraising landing_mailing        | Data as delivered, one schema for each source system        | The Cooperative                          |
| core      | core                                                         | Shared dimensions, facts and bridges                        | The Cooperative                          |
| mart      | mart_ticketing mart_fundraising mart_membership mart_mailing | Tables and views for reporting, one schema for each subject | The Cooperative, members and contractors |
| work      | work                                                         | Temporary tables and trial results                          | The Cooperative, members and contractors |

9.  Only the Cooperative creates schemas. A further source is named landing\_ and the source in one word. A further subject is named mart\_ and the subject in one word, and is requested as section 18 describes. Nothing is created in the public schema.

10. Core reads from landing. A mart reads from core and from its own schema. A mart does not read from landing, from work or from another mart. Data that two marts need is moved to core by the Cooperative.

11. A dimension or fact that core holds is used from core and is not copied into a mart.

12. Everything in work is dropped at 10:00 p.m. Detroit time every Sunday. No report, view or scheduled load may depend on it.  D15

13. A name in work begins with the three-letter code of the member that owns it, in lower case: rrm_renewal_check. Cooperative staff use bpa and Northline Reporting uses nlr. The Cooperative issues a code to any other contractor.

#### Table names

14. Names use lower-case letters, digits and underscores only, with an underscore between words. They begin with a letter and never need quotation marks in PostgreSQL.  D1

15. A name has no more than 30 characters, prefix included.  D2

16. Words are in the singular: fact_ticket_sale, dim_sale_channel. A word that has no singular in the sense used, such as dues, stays as it is.  D1

17. Every table carries its kind as a prefix.  D3

| **Prefix** | **Kind of table** | **What follows the prefix**                                                                      | **Example**                                  |
|------------|-------------------|--------------------------------------------------------------------------------------------------|----------------------------------------------|
| dim\_      | Dimension         | The thing one row describes                                                                      | dim_venue                                    |
| fact\_     | Fact              | The event one row records                                                                        | fact_pledge_payment                          |
| bridge\_   | Bridge            | The two dimensions it joins, with the one the facts point to first                               | bridge_constituent_household                 |
| summary\_  | Summary           | What is added up. Where a row stands for one thing, such as a constituent, that thing goes first | summary_ticket_sale summary_constituent_gift |

18. Where two summaries in one schema would take the same name, the later one adds the word that sets it apart: summary_ticket_sale_day.

19. A view is named as a table with the same content would be, with nothing to mark it as a view.  D3

20. A table name does not give a source system, a date, a version or the name of a person or tool, and does not use words such as report, copy or temporary.

> **Examples**

| **Wrong**              | **Right**                  | **Why**                                      |
|------------------------|----------------------------|----------------------------------------------|
| FactTicketSales        | fact_ticket_sale           | Lower case, underscores, singular            |
| dim_email_campaigns    | dim_mailing                | Agreed business term, singular               |
| vw_donor_summary       | summary_constituent_gift   | Kind as a prefix, no view mark, agreed terms |
| MEMBERSHIP_RENEWAL_RPT | summary_membership_renewal | Kind as a prefix, no word for report         |

#### Column names

21. Rules 3.1, 3.2 and 3.3 apply to column names.  D1, D2

22. A column name has at least two words, and the last is a class word from section 5.  D4

23. Words come in this order: role, subject, qualifier, class word. The subject is left out only where the name is clear without it on a report heading. In prior_membership_level_key, prior is the role, membership level the subject and key the class word.

24. The same name means the same thing, with the same data type and length, in every table. A different meaning takes a different name: annual_dues_amount is what a level costs, and paid_dues_amount is what a person paid.

25. Where a thing has identifiers from two source systems, the system goes in front in every table: ticketing_constituent_id, fundraising_constituent_id.

26. A flag is named for what is so when it is true. It does not begin with is, has or was.

27. A column that holds a day ends in \_date. A column that holds a day and a time ends in \_timestamp.  D13

> **Examples**

| **Wrong**       | **Right**             | **Why**                                        |
|-----------------|-----------------------|------------------------------------------------|
| PerfDate        | performance_timestamp | It holds the curtain time as well as the day   |
| Cap             | venue_capacity_count  | Spelled out, with a class word                 |
| SeatsAvail      | on_sale_seat_count    | It holds the seats put on sale, not those left |
| is_member_scan  | membership_card_flag  | Agreed terms, without is in front              |
| LIFETIME_GIVING | lifetime_gift_amount  | Agreed term, with a class word                 |

#### Class words and data types

28. These fifteen class words are the only ones used. Each has one written form and the data type shown.  D4

| **Class word** | **Kind of value**                                                                              | **PostgreSQL type** | **Example**            |
|----------------|------------------------------------------------------------------------------------------------|---------------------|------------------------|
| key            | A key made by the warehouse, or a pointer to one.                                              | bigint              | constituent_key        |
| id             | An identifier issued by a source system, whatever the source calls it.                         | varchar(n)          | pledge_id              |
| code           | A value from a fixed list.                                                                     | varchar(n)          | payment_method_code    |
| name           | What a person, place or thing is called.                                                       | varchar(n)          | venue_name             |
| description    | Wording that explains a code or a thing.                                                       | varchar(n)          | price_type_description |
| text           | Any other characters held as given, such as a phone number, an address line or a printed seat. | varchar(n)          | seat_row_text          |
| date           | A day.                                                                                         | date                | first_purchase_date    |
| timestamp      | A moment, with its time zone.                                                                  | timestamptz         | sale_timestamp         |
| year           | A calendar or fiscal year in four digits.                                                      | integer             | fiscal_year            |
| number         | A position in an order or calendar, counted from 1, and the number of a load run.              | integer             | order_line_number      |
| count          | How many whole things. Negative where a row reverses an earlier one.                           | integer             | ticket_count           |
| amount         | Money in US dollars, exact to the cent.                                                        | numeric(18,2)       | net_sale_amount        |
| percent        | A percentage. 15 percent is 15.00.                                                             | numeric(7,2)        | discount_percent       |
| factor         | A multiplier that shares an amount in a bridge table. The shares add to 1.                     | numeric(5,4)        | allocation_factor      |
| flag           | True or false.                                                                                 | boolean             | volunteer_flag         |

29. Three tests settle the class word for a number or code. If it picks out one record in a source system, it is an \_id, even where the source calls it a number or a code. If it is one of a fixed list of values, it is a \_code. If it gives a position, it is a \_number.  D7

30. Money is in US dollars and exact to the cent. The types money, real and double precision are not used for any column.  D11

31. A percentage or rate is held as a percentage in a \_percent column: 15 percent is 15.00, not 0.15.  D11, D12

32. A \_factor column is used only in a bridge table, to share an amount. Anything a report would show as a percentage is a \_percent.

33. A moment is held as timestamptz. The Cooperative sets the time zone of the database to America/Detroit, so that reports show Detroit time.  D13

34. A day worked out from a moment is the Detroit day: (sale_timestamp at time zone 'America/Detroit')::date.

35. Text columns are varchar(n). The types char and text are not used. Trailing blanks are removed on loading.

36. A calculated column is cast to the type of its class word, because PostgreSQL returns bigint from a count and numeric without a fixed scale from a sum of money.

> **Examples**

| **Wrong**                | **Right**                            | **Why**                                                        |
|--------------------------|--------------------------------------|----------------------------------------------------------------|
| CustomerID int           | ticketing_constituent_id varchar(12) | A source identifier is text                                    |
| TktTypeCd varchar(8)     | price_type_id varchar(8)             | It picks out a price type in ticketing, so it is an identifier |
| discount_rate float 0.15 | discount_percent numeric(7,2) 15.00  | No floating point, and held as a percentage                    |
| FirstPurchDt datetime    | first_purchase_date date             | A day has no time                                              |
| CURR_IND char(1) Y       | row_current_flag boolean true        | Yes/no values are true or false                                |

#### Abbreviations

37. Words are spelled out unless they are on this list.  D6

| **Short form** | **Stands for** | **Why it is listed**                      | **Used in**                |
|----------------|----------------|-------------------------------------------|----------------------------|
| org            | organization   | A member organization of the Cooperative. | dim_org, org_key, org_code |
| gl             | general ledger | Initialism in everyday use.               | gl_account_id              |

> The list is this short because every name in the present inventory fits within 30 characters with all other words spelled out.

38. Once a word is on the list, the short form is always used. One short form stands for one word only.  D6

39. A word is added only if it has nine letters or more and a name that needs it cannot be brought within 30 characters by rewording. Initialisms in everyday use may be added.  D6

40. Class words and table prefixes are outside these rules and are written as this standard gives them.  D6

41. The short forms in version 1.1 are withdrawn, except org. Annex C gives what to write in their place.

> **Examples**

| **Wrong**      | **Right**                    | **Why**                                                         |
|----------------|------------------------------|-----------------------------------------------------------------|
| CURR_FY_GIVING | this_fiscal_year_gift_amount | Spelled out. With current for this, it would have 31 characters |
| PLDG_PMT_SK    | pledge_payment_key           | Pledge and payment have fewer than nine letters                 |
| TRANS_TYP_CD   | transaction_type_code        | Spelled out, with the class word in full                        |

#### Business terms

42. These terms are used in names, in place of the words shown beside them.  D5

| **Term**         | **Meaning**                                                                                                 | **Replaces**                   |
|------------------|-------------------------------------------------------------------------------------------------------------|--------------------------------|
| constituent      | A person, business or foundation on record with a member, as buyer, giver, cardholder or recipient of mail. | customer, patron, donor        |
| household        | Constituents who share an address and are written to together.                                              | family, HH                     |
| org              | A member organization of the Cooperative. “Member” is not used in names, since members also have members.   | member, client                 |
| membership       | What a person buys from a museum or theatre in order to belong to it.                                       | member                         |
| membership level | The class of membership, such as Dual or Family.                                                            | tier, category                 |
| gift             | Money or property given, whether or not something comes back.                                               | contribution, donation, giving |
| pledge           | A promise to give, paid in one or more pledge payments.                                                     | commitment                     |
| gift officer     | The staff member or volunteer credited with a gift.                                                         | solicitor, fundraiser          |
| campaign         | A fundraising campaign or appeal, and nothing else.                                                         | appeal, drive                  |
| mailing          | One email sent to a list.                                                                                   | email campaign, e-blast        |
| production       | The title under which performances are grouped, including an exhibition.                                    | show, title                    |
| performance      | One dated occasion that tickets are sold for, including a timed entry.                                      | event                          |
| venue            | A hall, theatre or gallery.                                                                                 | facility, location             |
| price type       | Full price, senior, student and so on.                                                                      | ticket type                    |
| promotion        | An offer with a code the buyer enters.                                                                      | promo code, offer              |
| admission        | One ticket or card scanned at a door.                                                                       | attendance, scan, visit        |

43. The terms govern names only. Values in the data, such as a membership level called Patron, stay as the source gives them.

44. The word member is not used in names. MBR in version 1.1 stood for two things: a member organization is org, and what a person buys is membership.  D5

45. Gift is used only for money or property given to a member. A membership bought for someone else is bought as a present.

> **Examples**

| **Wrong**                          | **Right**              | **Why**                                                |
|------------------------------------|------------------------|--------------------------------------------------------|
| campaign_key in fact_email_sends   | mailing_key            | Campaign means fundraising and nothing else            |
| campaign_id in dim_email_campaigns | mailing_id             | As above. campaign_id now belongs to dim_campaign      |
| GIFT_MBR_IND                       | bought_as_present_flag | No money was given, so it is not a gift                |
| ShowTitle                          | production_name        | Production replaces both show and title                |
| NoMailFlg                          | no_postal_mail_flag    | A mailing is an email, so postal mail is named in full |

#### Keys, constraints and indexes

46. Every dimension and fact table has one key made by the warehouse. It is named for the table without its prefix, ends in \_key, is the primary key, and is generated by the database as an identity column, except in dim_date. Bridge and summary tables have none. Their primary keys are set by rules 11.2 and 15.2.  D7

47. Keys carry no meaning. Nothing is read from a key or sorted by it. The one exception is date_key, which is the day as a whole number in the form YYYYMMDD: 20260627.  D9

48. A foreign key column has the same name as the key it points to.  D8

49. Where a table points to the same dimension twice, the main reference keeps the plain name and the other takes a role in front: constituent_key and recipient_constituent_key. A pointer to dim_date always takes a role: sale_date_key.  D8

50. Every foreign key column has a foreign key constraint, in marts as well as in core. The Cooperative grants builders the REFERENCES right on core tables.

51. Constraints and indexes are named by the builder as follows, and not left for PostgreSQL to name. Where one covers several columns, its name gives the first. A second one that would take the same name adds \_2.

| **Kind**    | **Pattern**          | **Example**                                   |
|-------------|----------------------|-----------------------------------------------|
| Primary key | pk\_ table           | pk_fact_ticket_sale                           |
| Foreign key | fk\_ table \_ column | fk_fact_ticket_sale_recipient_constituent_key |
| Unique      | uq\_ table \_ column | uq_dim_constituent_ticketing_constituent_id   |
| Check       | ck\_ table \_ column | ck_fact_gift_payment_method_code              |
| Index       | ix\_ table \_ column | ix_fact_ticket_sale_sale_date_key             |

52. These names may have up to 63 characters. PostgreSQL cuts a longer one without stopping, so a name that would exceed 63 leaves out the prefix of the table.  D2

53. Every foreign key column in a fact or bridge table has an index, unless it is the first column of the primary key or of a unique constraint. PostgreSQL does not create these itself. Any other index needs a report or load that it speeds up, and a comment on the index naming it.

> **Examples**

| **Wrong**                   | **Right**                   | **Why**                                             |
|-----------------------------|-----------------------------|-----------------------------------------------------|
| CUST_SK in FCT_CONTRIBUTION | constituent_key             | Same name as the key in dim_constituent             |
| SOFT_CR_CUST_SK             | soft_credit_constituent_key | Second pointer to the same dimension, role in front |
| GIFT_DT_SK                  | gift_date_key               | Role in front of date_key                           |
| PerfKey                     | performance_key             | Named for the table, spelled out                    |

#### Dimension tables

54. The table comment states the grain of a dimension: one row for each thing, or one row for each version of it where the table keeps history.

55. Columns come in this order: the key, source identifiers, org_code, foreign keys, the columns that describe the thing, history columns, load columns.

56. The identifier from the source system is always kept. A unique constraint covers the \_id or \_code that identifies the thing, with org_code where the table has it and row_start_date where the table keeps history.

57. A dimension whose rows belong to a member carries org_code. Facts carry org_key.

58. Every dimension has rows with keys ‑1 and ‑2, as section 14 sets out. They are added in the script that creates the table.  D10

59. A dimension used in several roles is one table. There is no separate dimension for recipients, or for due dates.

> **Examples**

| **Wrong**                               | **Right**                                                                    | **Why**                                              |
|-----------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------|
| FacilityNo int in DimVenue              | venue_id varchar(12)                                                         | The source identifier is kept, under the agreed term |
| DimCustomer with CustomerID and DonorID | dim_constituent with ticketing_constituent_id and fundraising_constituent_id | Both identifiers are kept, each with its system      |
| A DimVenue row with key 0               | Rows with keys ‑1 and ‑2                                                     | Key 0 is withdrawn                                   |

#### Fact tables

60. The grain is settled before any column is chosen. It is written as one sentence beginning “One row per”, and that sentence opens the table comment. The present facts have these grains.

| **Fact table**              | **Grain**                                                      |
|-----------------------------|----------------------------------------------------------------|
| fact_ticket_sale            | One row per seat sold or returned.                             |
| fact_admission              | One row per ticket or membership card scanned at a door.       |
| fact_mailing_recipient      | One row per mailing per recipient.                             |
| fact_gift                   | One row per gift, per fund.                                    |
| fact_membership_transaction | One row per join, renewal, upgrade, downgrade or cancellation. |
| fact_pledge_payment         | One row per scheduled pledge payment.                          |

61. Every column is true of exactly that row. A figure at another level, such as a campaign goal or the total of an order, goes in another table.

62. The columns that make up the grain carry a unique constraint. In fact_pledge_payment they are pledge_id, payment_number and org_key.

63. Every fact has org_key and at least one date key. Foreign keys are never null.  D10

64. Where a dimension keeps history, the fact points to the version in force on the day of the event.

65. Measures are \_amount and \_count columns that can be added up across rows. Percentages and averages are worked out in summaries and views.

66. Apart from measures, a fact holds only keys, source identifiers, dates and times, codes, flags, positions such as order_line_number, and wording that belongs to that row alone, such as the printed seat. Names and descriptions of things belong in dimensions.

> **Examples**

| **Wrong**                      | **Right**                     | **Why**                                                                     |
|--------------------------------|-------------------------------|-----------------------------------------------------------------------------|
| “Contribution data”            | “One row per gift, per fund.” | It says what one row is, so a gift split between funds is not counted twice |
| venue_name in fact_admission   | venue_key                     | A description belongs in its dimension                                      |
| GOAL_AMT repeated on each gift | goal_amount in dim_campaign   | A goal belongs to the campaign, not to the gift                             |

#### Bridge tables

67. A bridge joins two dimensions where each side can have several of the other. bridge_constituent_household links constituents to their present and past households.

68. The primary key is the two foreign keys together, with row_start_date where the bridge keeps history, so that a person can leave a household and return to it.

69. A bridge used to share amounts has an allocation_factor. On any day, the factors in force for one household add to exactly 1. In other bridges the same holds for each row of the second dimension named.

70. A bridge holds no amounts or counts. Its table comment states the grain in the same form as a fact.

> **Examples**

| **Wrong**                           | **Right**                    | **Why**                                                             |
|-------------------------------------|------------------------------|---------------------------------------------------------------------|
| BRG_CUST_HH                         | bridge_constituent_household | Prefix in full, agreed terms                                        |
| ALLOC_FCTR 0.5000                   | allocation_factor 0.5000     | A multiplier stays a share of 1 and is not turned into a percentage |
| EXP_DT null for a present household | row_end_date 9999-12-31      | Bridges use the same history columns as dimensions                  |

#### History

71. dim_constituent, dim_membership_level and bridge_constituent_household keep history. All other core dimensions are overwritten. Whether a new table keeps history is settled before it is built and stated in its comment.

72. Every table that keeps history has these three columns, with these names, and no others for the purpose.  D14

| **Column**       | **Type**         | **Holds**                                                                    |
|------------------|------------------|------------------------------------------------------------------------------|
| row_start_date   | date not null    | First day the version applies.                                               |
| row_end_date     | date not null    | Last day the version applies. 9999-12-31 on the current version, never null. |
| row_current_flag | boolean not null | True on the current version only.                                            |

73. Both days are included, and the next version starts on the day after the last one ends. The version in force on a given day is found with sale_date between row_start_date and row_end_date, with the day wanted in place of sale_date.

74. A thing has at most one version a day. A second change on the same day overwrites that day’s version.

75. The table comment lists the columns whose change starts a new version. A change in any other column overwrites the current version. dim_constituent starts a version when name, address or household changes, and dim_membership_level when dues or benefits change.

76. Constituents are counted by org_code and source identifier, never by constituent_key, because one constituent has a key for each version.

> **Examples**

| **Wrong**                          | **Right**                  | **Why**                                                                         |
|------------------------------------|----------------------------|---------------------------------------------------------------------------------|
| RowStartDate, EFF_DT               | row_start_date             | One name in every table                                                         |
| EXP_DT null on the current version | row_end_date 9999-12-31    | One way of marking the current version, and the test in 12.3 works on every row |
| IsCurrent, CURR_IND                | row_current_flag           | One name, true or false                                                         |
| EXP_DT in FCT_MBR_TRANS            | membership_expiration_date | The day a membership runs out is not the end of a version                       |

#### Load columns

77. These columns record when and by which run a row was loaded. They come last in the table, in this order.  D14

| **Column**       | **Type**             | **Holds**                                                                    | **Required in**               |
|------------------|----------------------|------------------------------------------------------------------------------|-------------------------------|
| load_timestamp   | timestamptz not null | When the row was first loaded. In a table rebuilt whole, when it was rebuilt | Every table                   |
| update_timestamp | timestamptz          | When a load last changed the row. Null until then                            | Dimensions, facts and bridges |
| load_run_number  | integer not null     | The run that last wrote the row                                              | Every table                   |

78. They are set by the load, never by hand. Views do not need them.

79. Run numbers come from one sequence, core.load_run_sequence, which the Cooperative keeps for all loads. A load takes one number when it starts and writes it to every row it touches. Builders of marts use the same sequence.

> **Examples**

| **Wrong**                         | **Right**       | **Why**                                                 |
|-----------------------------------|-----------------|---------------------------------------------------------|
| LoadDate, LOAD_DTTM, dw_loaded_at | load_timestamp  | One name in every table                                 |
| RUN_DTTM, RefreshDt               | load_timestamp  | A rebuild is a load                                     |
| BatchID, BATCH_NO                 | load_run_number | One name. The warehouse issues it, so it is not an \_id |

#### Nulls and unknown values

80. In every dimension, key ‑1 means unknown and key ‑2 means not applicable. Key 0 is not used.  D10

81. Key ‑2 is used where the thing does not exist for that row. Key ‑1 is used where it exists, or may exist, and was not recorded or not matched.

| **Case**                                  | **Column**                                                | **Key** |
|-------------------------------------------|-----------------------------------------------------------|---------|
| General museum entry, with no performance | performance_key in fact_admission                         | ‑2      |
| Ticket sold without a promotion           | promotion_key in fact_ticket_sale                         | ‑2      |
| Gift with no soft credit                  | soft_credit_constituent_key in fact_gift                  | ‑2      |
| Gift with no gift officer                 | gift_officer_key in fact_gift                             | ‑2      |
| Join, with no earlier level               | prior_membership_level_key in fact_membership_transaction | ‑2      |
| Pledge payment still open                 | paid_date_key in fact_pledge_payment                      | ‑2      |
| Cardholder or buyer not matched           | constituent_key in fact_admission                         | ‑1      |
| Recipient of a ticket not given           | recipient_constituent_key in fact_ticket_sale             | ‑1      |

82. Foreign keys are never null in facts, dimensions or bridges.  D10

83. Rows ‑1 and ‑2 are filled as follows. Any other column is null where it may be.

| **Column**                                                                                                | **Row ‑1** | **Row ‑2**     |
|-----------------------------------------------------------------------------------------------------------|------------|----------------|
| The name or description of the thing. In dim_constituent, last_name. In dim_date, day_name and month_name | Unknown    | Not applicable |
| \_id that cannot be null                                                                                  | ‑1         | ‑2             |
| \_code that cannot be null                                                                                | ?          | ‑              |
| Foreign keys                                                                                              | ‑1         | ‑2             |
| \_flag, except row_current_flag                                                                           | false      | false          |
| \_count, \_amount and \_number that cannot be null                                                        | 0          | 0              |
| \_timestamp that cannot be null, except load_timestamp                                                    | 1900-01-01 | 1900-01-01     |
| row_start_date                                                                                            | 1900-01-01 | 1900-01-01     |
| row_end_date                                                                                              | 9999-12-31 | 9999-12-31     |
| row_current_flag                                                                                          | true       | true           |

84. Outside rows ‑1 and ‑2, a missing value in a column that is not a key is null. An empty string, a zero, “N/A” or an invented date is not used for it. row_end_date is the one exception.

85. A flag is never null. Where the source is silent the flag is false and the comment says so. Where unknown must be told apart from no, a \_code is used.

86. Zero in an amount or count means none. A percentage or average whose divisor is zero is null.

> **Examples**

| **Wrong**                                | **Right**                       | **Why**                 |
|------------------------------------------|---------------------------------|-------------------------|
| PromoKey 0 for no promotion              | promotion_key ‑2                | Not applicable          |
| customer_key 0 for an unknown cardholder | constituent_key ‑1              | Unknown                 |
| DonorID empty                            | fundraising_constituent_id null | A missing value is null |

#### Summary tables and views in marts

87. A dimension, fact or bridge built in a mart follows every rule for those tables in core.

88. A summary table states its grain as rule 10.1 requires, and its primary key is the columns that make up the grain. In summary_ticket_sale they are org_code, sale_year, sale_month_number and sale_channel_code.

89. A summary may carry codes, source identifiers and names in place of keys, so that it can be read without a join. They keep the names they have in the dimension.

90. A percentage or average stands beside the two figures it is made from. renewal_percent stands beside renewed_membership_count and expired_membership_count.

91. A summary is built as a view. It is built as a table only where the view takes more than 30 seconds to open in the reporting tool, or where past figures must be kept as they stood. A table is rebuilt by a scheduled load, and its comment gives the schedule.

92. A view lists its columns by name and never uses select \*. Its column names and types follow sections 4 and 5.

93. A view reads tables only. It does not read another view.

94. Materialized views are not used, because they cannot carry a primary key. A summary table is built instead.

> **Examples**

| **Wrong**                   | **Right**                                                             | **Why**                                       |
|-----------------------------|-----------------------------------------------------------------------|-----------------------------------------------|
| RNW_PCT 0.6200              | renewal_percent 62.00                                                 | Held as a percentage                          |
| Yr, Mo in MonthlySalesByOrg | sale_year, sale_month_number                                          | They say whose year and month they are        |
| sum(gift_amount)            | sum(gift_amount) cast to numeric(18,2) and named lifetime_gift_amount | Named, and cast to the type of its class word |

#### Comments on tables and columns


… (the rest is in the original file)

## BPASC\_DW\_Standard\_v2.0\_Workbook.xlsx

[Open the file](output/BPASC_DW_Standard_v2.0_Workbook.xlsx) · Excel workbook, 29 KB

**Sheet: Abbreviations**

| Approved abbreviations, version 2.0 |   |   |   |
|---|---|---|---|
| All other words are spelled out. Once a word is listed, the short form is always used. Class words and table prefixes are outside this list (section 6 of the standard). |   |   |   |
| Short form | Stands for | Why it is listed | Used in |
| org | organization | A member organization of the Cooperative | dim\_org, org\_key, org\_code |
| gl | general ledger | Initialism in everyday use | gl\_account\_id |

**Sheet: Class words**

| Class words and PostgreSQL data types, version 2.0 |   |   |   |   |   |
|---|---|---|---|---|---|
| Every column name ends in one of these fifteen words and takes the data type beside it (section 5 of the standard). |   |   |   |   |   |
| Class word | Kind of value | PostgreSQL data type | Length or precision | Present endings it replaces | Example |
| key | A key made by the warehouse, or a pointer to one | bigint | None | Key, \_SK, \_key | constituent\_key |
| id | An identifier issued by a source system, whatever the source calls it | varchar(n) | n as issued. varchar(12) where the source issues whole numbers | ID, No, \_NO, some Cd | pledge\_id |
| code | A value from a fixed list | varchar(n) | n = longest code on the list | Cd, \_CD, Type, Status | payment\_method\_code |
| name | What a person, place or thing is called | varchar(n) | n as in the source, 14 or more where rows -1 and -2 must be named | Name, \_NM, Title | venue\_name |
| description | Wording that explains a code or a thing | varchar(n) | n as in the source, 14 or more where rows -1 and -2 must be named | Desc, \_description | price\_type\_description |
| text | Any other characters held as given, such as a phone number, an address line or a printed seat | varchar(n) | n as in the source | Email, HomePh, Addr1, SeatNo | seat\_row\_text |
| date | A day | date | None | Date, Dt, \_DT, valid\_from | first\_purchase\_date |
| timestamp | A moment, with its time zone | timestamptz | None | \_DTTM, \_at, and Date or Dt with a time | sale\_timestamp |
| year | A calendar or fiscal year in four digits | integer | None | Yr, \_YR | fiscal\_year |
| number | A position in an order or calendar, counted from 1, and the number of a load run | integer | None | Ln, \_SEQ, Mo, Qtr, BatchID | order\_line\_number |
| count | How many whole things. Negative where a row reverses an earlier one | integer | None | Qty, \_CT, opens, TktsSold | ticket\_count |
| amount | Money in US dollars, exact to the cent | numeric(18,2) | Always 18,2 | Amt, \_AMT, Price, Fee, Sales | net\_sale\_amount |
| percent | A percentage. 15 percent is 15.00 | numeric(7,2) | Always 7,2, which leaves room for growth figures above 999.99 | Pct, \_PCT, \_rate | discount\_percent |
| factor | A multiplier that shares an amount in a bridge table. The shares add to 1 | numeric(5,4) | Always 5,4 | \_FCTR | allocation\_factor |
| flag | True or false | boolean | None | Flg, \_IND, is\_, was\_ | volunteer\_flag |

**Sheet: New names**

| New names of existing objects, version 2.0 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 23 tables, 1 view and 290 columns, in the order of the inventory of March 2, 2026. “Change to values” says what must be done to the values themselves in the move, and None means that they move unchanged. 132 columns change. The two objects marked “Do not migrate”, dbo.FactTicketSales\_BAK\_20220614 … |   |   |   |   |   |   |   |   |   |   |
| Kind | Present schema | Present table or view | Present column | New schema | New table or view | New column | Present data type | New data type | Change to values | Note |
| Table | dbo | BRG\_CUST\_HH |   | core | bridge\_constituent\_household |   |   |   |   | Primary key becomes constituent\_key, household\_key, row\_start\_date (rule 11.2). Columns added in the move: update\_timestamp (rule 17.8). |
| Column | dbo | BRG\_CUST\_HH | CUST\_SK | core | bridge\_constituent\_household | constituent\_key | int | bigint | Any 0 becomes -1. Values already at -1 stay. |   |
| Column | dbo | BRG\_CUST\_HH | HH\_SK | core | bridge\_constituent\_household | household\_key | int | bigint | Any 0 becomes -1. Values already at -1 stay. |   |
| Column | dbo | BRG\_CUST\_HH | ROLE\_CD | core | bridge\_constituent\_household | household\_role\_code | char(2) | varchar(2) | None |   |
| Column | dbo | BRG\_CUST\_HH | ALLOC\_FCTR | core | bridge\_constituent\_household | allocation\_factor | decimal(5,4) | numeric(5,4) | None | Stays a multiplier that adds to 1 within a household. It is not a percentage. |
| Column | dbo | BRG\_CUST\_HH | EFF\_DT | core | bridge\_constituent\_household | row\_start\_date | date | date | None | Same history columns on every table that keeps history. |
| Column | dbo | BRG\_CUST\_HH | EXP\_DT | core | bridge\_constituent\_household | row\_end\_date | date | date | Null becomes 9999-12-31. | Last day in the household, not an expiration. Same history columns on every table that keeps history. |
| Column | dbo | BRG\_CUST\_HH | CURR\_IND | core | bridge\_constituent\_household | row\_current\_flag | char(1) | boolean | Y becomes true, N becomes false. | Same history columns on every table that keeps history. |
| Column | dbo | BRG\_CUST\_HH | LOAD\_DTTM | core | bridge\_constituent\_household | load\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | BRG\_CUST\_HH | BATCH\_NO | core | bridge\_constituent\_household | load\_run\_number | int | integer | None |   |
| Table | dbo | DIM\_CAMPAIGN |   | core | dim\_campaign |   |   |   |   |   |
| Column | dbo | DIM\_CAMPAIGN | CAMP\_SK | core | dim\_campaign | campaign\_key | int | bigint | The unknown row keeps -1. A row with key -2, Not applicable, is added. |   |
| Column | dbo | DIM\_CAMPAIGN | CAMP\_NO | core | dim\_campaign | campaign\_id | varchar(10) | varchar(10) | None | Issued by the source system, so it ends in \_id. |
| Column | dbo | DIM\_CAMPAIGN | ORG\_CD | core | dim\_campaign | org\_code | char(3) | varchar(3) | None |   |
| Column | dbo | DIM\_CAMPAIGN | CAMP\_NM | core | dim\_campaign | campaign\_name | varchar(80) | varchar(80) | None |   |
| Column | dbo | DIM\_CAMPAIGN | CAMP\_TYP\_CD | core | dim\_campaign | campaign\_type\_code | char(2) | varchar(2) | None |   |
| Column | dbo | DIM\_CAMPAIGN | STRT\_DT | core | dim\_campaign | campaign\_start\_date | date | date | None |   |
| Column | dbo | DIM\_CAMPAIGN | END\_DT | core | dim\_campaign | campaign\_end\_date | date | date | None |   |
| Column | dbo | DIM\_CAMPAIGN | GOAL\_AMT | core | dim\_campaign | goal\_amount | decimal(18,2) | numeric(18,2) | None |   |
| Column | dbo | DIM\_CAMPAIGN | LOAD\_DTTM | core | dim\_campaign | load\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_CAMPAIGN | UPD\_DTTM | core | dim\_campaign | update\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_CAMPAIGN | BATCH\_NO | core | dim\_campaign | load\_run\_number | int | integer | None |   |
| Table | dbo | dim\_email\_campaigns |   | core | dim\_mailing |   |   |   |   | An email is a mailing. Campaign is kept for fundraising. Columns added in the move: update\_timestamp, load\_run\_number (rule 17.8). |
| Column | dbo | dim\_email\_campaigns | campaign\_key | core | dim\_mailing | mailing\_key | int | bigint | The unknown row, key 0, becomes -1. A row with key -2, Not applicable, is added. | Not the fundraising campaign\_key. |
| Column | dbo | dim\_email\_campaigns | campaign\_id | core | dim\_mailing | mailing\_id | varchar(24) | varchar(24) | None | Not the fundraising campaign\_id. |
| Column | dbo | dim\_email\_campaigns | org\_code | core | dim\_mailing | org\_code | char(3) | varchar(3) | None |   |
| Column | dbo | dim\_email\_campaigns | campaign\_name | core | dim\_mailing | mailing\_name | varchar(120) | varchar(120) | None |   |
| Column | dbo | dim\_email\_campaigns | subject\_line | core | dim\_mailing | subject\_line\_text | varchar(200) | varchar(200) | None |   |
| Column | dbo | dim\_email\_campaigns | list\_name | core | dim\_mailing | list\_name | varchar(80) | varchar(80) | None |   |
| Column | dbo | dim\_email\_campaigns | sent\_at | core | dim\_mailing | sent\_timestamp | datetime2(3) | timestamptz | Read as UTC, not Detroit time, when the zone is added. |   |
| Column | dbo | dim\_email\_campaigns | dw\_loaded\_at | core | dim\_mailing | load\_timestamp | datetime2(3) | timestamptz | Read as Detroit time when the zone is added. | The inventory gives no UTC note here, unlike the send and open times, so this is Detroit time. |
| Table | dbo | DIM\_FUND |   | core | dim\_fund |   |   |   |   |   |
| Column | dbo | DIM\_FUND | FUND\_SK | core | dim\_fund | fund\_key | int | bigint | The unknown row keeps -1. A row with key -2, Not applicable, is added. |   |
| Column | dbo | DIM\_FUND | FUND\_NO | core | dim\_fund | fund\_id | varchar(10) | varchar(10) | None | Issued by the source system, so it ends in \_id. |
| Column | dbo | DIM\_FUND | ORG\_CD | core | dim\_fund | org\_code | char(3) | varchar(3) | None |   |
| Column | dbo | DIM\_FUND | FUND\_NM | core | dim\_fund | fund\_name | varchar(80) | varchar(80) | None |   |
| Column | dbo | DIM\_FUND | RSTR\_CD | core | dim\_fund | restriction\_code | char(1) | varchar(1) | None |   |
| Column | dbo | DIM\_FUND | GL\_ACCT\_NO | core | dim\_fund | gl\_account\_id | varchar(20) | varchar(20) | None | Issued by the general ledger, so it ends in \_id. |
| Column | dbo | DIM\_FUND | ACTV\_IND | core | dim\_fund | active\_fund\_flag | char(1) | boolean | Y becomes true, N becomes false. |   |
| Column | dbo | DIM\_FUND | LOAD\_DTTM | core | dim\_fund | load\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_FUND | UPD\_DTTM | core | dim\_fund | update\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_FUND | BATCH\_NO | core | dim\_fund | load\_run\_number | int | integer | None |   |
| Table | dbo | DIM\_HH |   | core | dim\_household |   |   |   |   |   |
| Column | dbo | DIM\_HH | HH\_SK | core | dim\_household | household\_key | int | bigint | The unknown row keeps -1. A row with key -2, Not applicable, is added. |   |
| Column | dbo | DIM\_HH | HH\_NO | core | dim\_household | household\_id | varchar(12) | varchar(12) | None | Issued by the source system, so it ends in \_id. |
| Column | dbo | DIM\_HH | ORG\_CD | core | dim\_household | org\_code | char(3) | varchar(3) | None |   |
| Column | dbo | DIM\_HH | HH\_NM | core | dim\_household | household\_name | varchar(80) | varchar(80) | None |   |
| Column | dbo | DIM\_HH | ADDR\_LN1 | core | dim\_household | address\_line\_1\_text | varchar(60) | varchar(60) | None |   |
| Column | dbo | DIM\_HH | CITY\_NM | core | dim\_household | city\_name | varchar(40) | varchar(40) | None |   |
| Column | dbo | DIM\_HH | ST\_CD | core | dim\_household | state\_code | char(2) | varchar(2) | None |   |
| Column | dbo | DIM\_HH | ZIP\_CD | core | dim\_household | postal\_code | varchar(10) | varchar(10) | None |   |
| Column | dbo | DIM\_HH | CUST\_CT | core | dim\_household | constituent\_count | int | integer | None |   |
| Column | dbo | DIM\_HH | LOAD\_DTTM | core | dim\_household | load\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_HH | UPD\_DTTM | core | dim\_household | update\_timestamp | datetime2(0) | timestamptz | Read as Detroit time when the zone is added. |   |
| Column | dbo | DIM\_HH | BATCH\_NO | core | dim\_household | load\_run\_number | int | integer | None |   |
| Table | dbo | DIM\_MBR\_LVL |   | core | dim\_membership\_level |   |   |   |   | MBR here means membership, not member organization. Columns added in the move: update\_timestamp (rule 17.8). |
| Column | dbo | DIM\_MBR\_LVL | MBR\_LVL\_SK | core | dim\_membership\_level | membership\_level\_key | int | bigint | The unknown row keeps -1. A row with key -2, Not applicable, is added. |   |

… (257 more rows in the original file)
