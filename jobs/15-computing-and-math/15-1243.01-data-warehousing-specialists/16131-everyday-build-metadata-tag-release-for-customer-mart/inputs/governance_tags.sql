-- GOVERNANCE.TAGS  tag definitions, as deployed in production
-- Pulled with GET_DDL 2026-02-09. Values follow DG-014 v2.1.
-- Owner role for these objects: GOV_TAG_ADMIN (holds APPLY TAG ON ACCOUNT)
-- No masking policies are attached to any tag. Masking is a separate project, DG-022.

USE DATABASE GOVERNANCE;
USE SCHEMA TAGS;

-- object level --------------------------------------------------------------
CREATE TAG IF NOT EXISTS DATA_DOMAIN
  ALLOWED_VALUES 'CUSTOMER','LOYALTY','MARKETING','CREDIT','PET_SERVICES','TAX',
                 'INVENTORY','SALES','VENDOR','FINANCE','WORKFORCE','REFERENCE'
  COMMENT = 'Business subject area. One per table or view.';

CREATE TAG IF NOT EXISTS DATA_OWNER
  ALLOWED_VALUES 'MKT_LOYALTY','MKT_DIGITAL','CREDIT_SVC','PET_HEALTH','TAX_ACCTG',
                 'PRIVACY_OFC','DATA_MGMT','MERCH_OPS','SUPPLY_CHAIN','FIN_RPT','HR_OPS'
  COMMENT = 'Owning department code, DG-014 section 3.2.';

CREATE TAG IF NOT EXISTS DATA_STEWARD
  COMMENT = 'Network ID of the named steward, upper case. Open value list.';

CREATE TAG IF NOT EXISTS SOURCE_SYSTEM
  ALLOWED_VALUES 'CRM365','MDM_HUB','LOYALTY_ENG','PROMO_MGR','POS','PLCC_BANK','EMAIL_ESP',
                 'WEB_COMMERCE','PETRX','TAX_CERT','SURVEY','THIRD_PARTY','WMS','ERP_FIN',
                 'HRIS','EDW_DERIVED'
  COMMENT = 'System that supplies the rows. EDW_DERIVED for views.';

CREATE TAG IF NOT EXISTS REFRESH_CADENCE
  ALLOWED_VALUES 'INTRADAY','DAILY','WEEKLY','MONTHLY','ON_CHANGE','ON_QUERY'
  COMMENT = 'How often the object is loaded. ON_QUERY for views.';

CREATE TAG IF NOT EXISTS RETENTION_CLASS
  ALLOWED_VALUES 'R13M','R3Y','R7Y','R10Y','PERM','ACTIVE3Y','ACTIVE7Y'
  COMMENT = 'Retention class, DG-014 section 3.4. Tables only.';

CREATE TAG IF NOT EXISTS HIGHEST_SENSITIVITY
  ALLOWED_VALUES 'PUBLIC','INTERNAL','CONFIDENTIAL','RESTRICTED'
  COMMENT = 'Highest SENSITIVITY found on any column of the object.';

-- column level --------------------------------------------------------------
CREATE TAG IF NOT EXISTS SENSITIVITY
  ALLOWED_VALUES 'PUBLIC','INTERNAL','CONFIDENTIAL','RESTRICTED'
  COMMENT = 'Set on every column. Never set on the table or view itself.';

CREATE TAG IF NOT EXISTS PII_CATEGORY
  ALLOWED_VALUES 'NAME','CONTACT','ADDRESS','GOVT_ID','DOB','FINANCIAL','CREDENTIAL',
                 'CUST_ID','ONLINE_ID','DEMOGRAPHIC','EMP_ID','FREE_TEXT'
  COMMENT = 'Kind of personal data. Only where DG-014 section 4 gives one.';

-- retired -------------------------------------------------------------------
-- 2024 pilot tag. Taken off each schema as the schema comes onto DG-014.
-- Drop once no references are left.
CREATE TAG IF NOT EXISTS PII_FLAG
  ALLOWED_VALUES 'Y','N'
  COMMENT = 'RETIRED. 2024 pilot, set by column name search.';
