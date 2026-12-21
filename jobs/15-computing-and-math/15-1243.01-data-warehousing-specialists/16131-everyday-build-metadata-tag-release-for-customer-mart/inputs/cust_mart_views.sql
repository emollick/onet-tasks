-- EDW_PRD.CUST_MART views, GET_DDL output 2026-02-09

create or replace view EDW_PRD.CUST_MART.V_CREDIT_APP_SUMMARY_MTH (
    APP_MONTH_KEY, STORE_KEY, APP_CNT, APPROVED_CNT, APPROVAL_PCT,
    AVG_BUREAU_SCORE_NBR, AVG_STATED_INCOME_AMT
) as
select  trunc(a.APP_DATE_KEY / 100)::number(6,0)                     as APP_MONTH_KEY,
        a.STORE_KEY,
        count(*)                                                     as APP_CNT,
        sum(iff(a.DECISION_CD = 'A', 1, 0))                          as APPROVED_CNT,
        sum(iff(a.DECISION_CD = 'A', 1, 0)) / count(*)               as APPROVAL_PCT,
        round(avg(a.BUREAU_SCORE_NBR), 0)                            as AVG_BUREAU_SCORE_NBR,
        round(avg(a.STATED_INCOME_AMT), 0)                           as AVG_STATED_INCOME_AMT
from    EDW_PRD.CUST_MART.FACT_CREDIT_APP a
group by 1, 2
having  count(distinct a.CUSTOMER_KEY) >= 10;   -- HP 2024-06: no small stores


create or replace view EDW_PRD.CUST_MART.V_CUSTOMER_360 (
    CUSTOMER_KEY, LOYALTY_NBR, FULL_NM, EMAIL_ADDR, AGE_BAND_CD, HOUSEHOLD_NM,
    MAILING_ADDR_TXT, STATE_CD, TIER_NM, POINTS_CLOSE_QTY, SALES_12M_AMT,
    CARD_BALANCE_AMT, PET_CNT
) as
with pts as (
    select LOYALTY_ACCT_KEY, POINTS_CLOSE_QTY
    from   EDW_PRD.CUST_MART.FACT_POINTS_BALANCE_DLY
    where  SNAPSHOT_DATE_KEY = to_number(to_char(current_date - 1, 'YYYYMMDD'))
), sls as (
    select CUSTOMER_KEY, sum(NET_SALES_AMT) as SALES_12M_AMT
    from   EDW_PRD.CUST_MART.FACT_LOYALTY_TXN
    where  DATE_KEY >= to_number(to_char(dateadd(month, -12, current_date), 'YYYYMMDD'))
    group by CUSTOMER_KEY
), crd as (
    select CUSTOMER_KEY, STMT_BALANCE_AMT
    from   EDW_PRD.CUST_MART.FACT_CREDIT_ACCT_MTH
    qualify row_number() over (partition by CUSTOMER_KEY order by MONTH_KEY desc) = 1
), pet as (
    select CUSTOMER_KEY, count(*) as PET_CNT
    from   EDW_PRD.CUST_MART.DIM_PET
    where  PROFILE_STATUS_CD = 'A'
    group by CUSTOMER_KEY
)
select  c.CUSTOMER_KEY,
        c.LOYALTY_NBR,
        trim(coalesce(c.PREFERRED_NM, c.FIRST_NM) || ' ' || c.LAST_NM)  as FULL_NM,
        c.EMAIL_ADDR,
        case when c.BIRTH_DT is null                              then 'UNK'
             when datediff(year, c.BIRTH_DT, current_date) < 25   then '<25'
             when datediff(year, c.BIRTH_DT, current_date) < 45   then '25-44'
             when datediff(year, c.BIRTH_DT, current_date) < 65   then '45-64'
             else '65+' end                                             as AGE_BAND_CD,
        h.HOUSEHOLD_NM,
        a.ADDR_LINE_1 || ', ' || a.CITY_NM || ' ' || a.STATE_CD || ' ' || a.ZIP5_CD
                                                                        as MAILING_ADDR_TXT,
        a.STATE_CD,
        t.TIER_NM,
        pts.POINTS_CLOSE_QTY,
        sls.SALES_12M_AMT,
        crd.STMT_BALANCE_AMT                                            as CARD_BALANCE_AMT,
        pet.PET_CNT
from      EDW_PRD.CUST_MART.DIM_CUSTOMER c
left join EDW_PRD.CUST_MART.DIM_CUSTOMER_ADDRESS a
       on a.CUSTOMER_KEY = c.CUSTOMER_KEY and a.ADDRESS_TYPE_CD = 'BI'
left join EDW_PRD.CUST_MART.DIM_HOUSEHOLD h        on h.HEAD_CUSTOMER_KEY = c.CUSTOMER_KEY
left join EDW_PRD.CUST_MART.DIM_LOYALTY_ACCOUNT l  on l.CUSTOMER_KEY = c.CUSTOMER_KEY and l.ACCT_STATUS_CD = 'A'
left join EDW_PRD.CUST_MART.DIM_LOYALTY_TIER t     on t.LOYALTY_TIER_KEY = l.LOYALTY_TIER_KEY
left join pts on pts.LOYALTY_ACCT_KEY = l.LOYALTY_ACCT_KEY
left join sls on sls.CUSTOMER_KEY = c.CUSTOMER_KEY
left join crd on crd.CUSTOMER_KEY = c.CUSTOMER_KEY
left join pet on pet.CUSTOMER_KEY = c.CUSTOMER_KEY
where   c.CURRENT_FLG;


create or replace view EDW_PRD.CUST_MART.V_STORE_OFFER_DLY (
    DATE_KEY, STORE_KEY, OFFER_CD, OFFER_HEADLINE_TXT, REDEMPTION_CNT,
    DISCOUNT_GIVEN_AMT, VENDOR_BILLED_AMT
) as
select  r.DATE_KEY,
        r.STORE_KEY,
        o.OFFER_CD,
        o.OFFER_HEADLINE_TXT,
        count(*)                  as REDEMPTION_CNT,
        sum(r.DISCOUNT_GIVEN_AMT) as DISCOUNT_GIVEN_AMT,
        sum(r.VENDOR_BILLED_AMT)  as VENDOR_BILLED_AMT
from    EDW_PRD.CUST_MART.FACT_OFFER_REDEMPTION r
join    EDW_PRD.CUST_MART.DIM_OFFER o on o.OFFER_KEY = r.OFFER_KEY
group by 1, 2, 3, 4;
