ETRM REPORT 4410 - OPEN PHYSICAL DEALS
Run 10/01/2026 06:42  cutoff: close of business 09/30/2026
Owner: Energy Risk Middle Office (J. Sanders)

Scope    All deals with any delivery after 09/30/2026. Deals that finished
         on or before 09/30 have dropped off; their September volumes are in
         the Settlements file.
         start_date is the original start. Deals already flowing show the
         original date, not the next delivery day.

Fields
b_s             from Manzano's side. SELL = we deliver, they pay us.
cpty            counterparty code, see counterparty master
agreement_id    master agreement the confirm was written under
profile         power: On-Peak, Off-Peak, ATC, standard western blocks at
                the hub. gas: Baseload, same quantity every day.
price_type      FIXED = price_or_adder is $/MWh or $/MMBtu
                INDEX = price_or_adder is added to the index named
quantity / uom  MW in each hour of the profile, or MMBtu per day.
                Not a total. The report does not carry deal totals.
firmness        as on the confirm
status          LIVE        in force
                VOID        entered in error or busted same day
                SUPERSEDED  replaced by an amended ticket (next number)

Not in this report: financial swaps, options (none open), transmission,
imbalance, and the retail/franchise book.

Known issue: deal totals were in the 2023 version of this report and were
taken out after the DST bug. Ticket 88213 still open with the vendor.
