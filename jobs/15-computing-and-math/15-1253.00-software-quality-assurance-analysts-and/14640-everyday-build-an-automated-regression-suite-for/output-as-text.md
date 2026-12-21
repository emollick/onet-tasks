# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## run\_rc2.txt

[Open the file](output/run_rc2.txt) · text, 82 KB

```
==============================================================================
YardTicket posting engine tests for rules 3.4
Build    3.4.0-rc2
File     3.4.0-rc2/posting.py
         sha256 517caa8bf48d51e5cdb81dbd19a5108db6e06739a28e96a91e79dc1b68f0ba80
File     3.4.0-rc2/schema.sql
         sha256 b0a6287f0bf12930100499cbe7e81c07c60cfd90ddbc1da32709ee7a7496fb58
Python   3.13.18, SQLite 3.53.1
==============================================================================
test_R01_customer_on_file_gets_an_open_ticket (tests.test_1_opening.Opening.test_R01_customer_on_file_gets_an_open_ticket)
A customer on file gets a ticket with status OPEN. ... ok
test_R01_customer_on_hold_is_refused (tests.test_1_opening.Opening.test_R01_customer_on_hold_is_refused)
Customer 1042 is on hold in the seed data. ... ok
test_R01_opening_writes_only_the_ticket_and_the_next_number (tests.test_1_opening.Opening.test_R01_opening_writes_only_the_ticket_and_the_next_number)
Opening a ticket adds one ticket row and moves the number on, nothing else. ... ok
test_R01_unknown_customer_is_refused (tests.test_1_opening.Opening.test_R01_unknown_customer_is_refused)
Customer 9999 is not on file. ... ok
test_R02_own_truck_is_accepted (tests.test_1_opening.Opening.test_R02_own_truck_is_accepted)
Truck OVW-1 belongs to customer 1004. ... ok
test_R02_truck_of_another_customer_is_refused (tests.test_1_opening.Opening.test_R02_truck_of_another_customer_is_refused)
Truck NDL-1 is on file, but for customer 1070. ... ok
test_R02_unknown_truck_is_refused (tests.test_1_opening.Opening.test_R02_unknown_truck_is_refused)
Truck XXX-9 is not on file for anyone. ... ok
test_R03_number_of_a_voided_ticket_is_not_used_again (tests.test_1_opening.Opening.test_R03_number_of_a_voided_ticket_is_not_used_again)
Ticket 1 is voided; the next one is 2 and ticket 1 keeps its number. ... ok
test_R03_numbers_run_in_sequence (tests.test_1_opening.Opening.test_R03_numbers_run_in_sequence)
Prefix, hyphen, six digits, counting up by one. ... ok
test_R03_refused_opening_uses_no_number__customer_on_hold (tests.test_1_opening.Opening.test_R03_refused_opening_uses_no_number__customer_on_hold)
Ticket 1, a refused opening, then ticket 2. ... ok
test_R03_refused_opening_uses_no_number__unknown_customer (tests.test_1_opening.Opening.test_R03_refused_opening_uses_no_number__unknown_customer)
Ticket 1, a refused opening, then ticket 2. ... ok
test_R03_refused_opening_uses_no_number__wrong_truck (tests.test_1_opening.Opening.test_R03_refused_opening_uses_no_number__wrong_truck)
Ticket 1, a refused opening, then ticket 2. ... ok
test_R03_six_digits_across_a_carry (tests.test_1_opening.Opening.test_R03_six_digits_across_a_carry)
The number keeps six digits when it goes from 999 to 1000. ... ok
test_R01_opened_ticket_is_saved (tests.test_1_opening.SavedWork.test_R01_opened_ticket_is_saved)
A second connection sees the new ticket. ... ok
test_R08_added_line_is_saved (tests.test_1_opening.SavedWork.test_R08_added_line_is_saved)
A second connection sees the new line. ... ok
test_R17_posted_ticket_is_saved (tests.test_1_opening.SavedWork.test_R17_posted_ticket_is_saved)
A second connection sees everything posting wrote. ... ok
test_R20_voided_ticket_is_saved (tests.test_1_opening.SavedWork.test_R20_voided_ticket_is_saved)
A second connection sees everything voiding wrote. ... ok
test_R06_R07_percent_that_rounds_up_to_the_whole_weight_is_refused (tests.test_2_weights.Deductions.test_R06_R07_percent_that_rounds_up_to_the_whole_weight_is_refused)
50 percent of 1 lb is 0.5 lb, which goes up to 1 and leaves nothing. ... FAIL
test_R06_deduction_is_good__lb_1_lowest (tests.test_2_weights.Deductions.test_R06_deduction_is_good__lb_1_lowest)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__lb_leaves_1_lb (tests.test_2_weights.Deductions.test_R06_deduction_is_good__lb_leaves_1_lb)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__pct_0_5_lowest (tests.test_2_weights.Deductions.test_R06_deduction_is_good__pct_0_5_lowest)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__pct_49_5 (tests.test_2_weights.Deductions.test_R06_deduction_is_good__pct_49_5)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__pct_50_highest (tests.test_2_weights.Deductions.test_R06_deduction_is_good__pct_50_highest)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__pct_50_leaves_1_lb (tests.test_2_weights.Deductions.test_R06_deduction_is_good__pct_50_leaves_1_lb)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_good__pct_7_whole (tests.test_2_weights.Deductions.test_R06_deduction_is_good__pct_7_whole)
Deductions at the limits are accepted. ... ok
test_R06_deduction_is_refused__lb_0 (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__lb_0)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__lb_fraction (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__lb_fraction)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__lb_leaves_0 (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__lb_leaves_0)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__lb_more_than_there_is (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__lb_more_than_there_is)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__lb_negative (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__lb_negative)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_0 (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_0)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_0_4_under_the_lowest (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_0_4_under_the_lowest)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_2_25_not_a_step (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_2_25_not_a_step)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_3_1_not_a_step (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_3_1_not_a_step)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_50_5_over_the_highest (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_50_5_over_the_highest)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_negative (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_negative)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__pct_without_a_value (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__pct_without_a_value)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__unknown_type (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__unknown_type)
Anything else is E-DEDUCT. ... ok
test_R06_deduction_is_refused__value_without_a_type (tests.test_2_weights.Deductions.test_R06_deduction_is_refused__value_without_a_type)
Anything else is E-DEDUCT. ... ok
test_R06_percent_is_of_gross_less_tare (tests.test_2_weights.Deductions.test_R06_percent_is_of_gross_less_tare)
10 percent of 1,000 - 400 = 600 lb is 60 lb, not 100. ... ok
test_R07_exact_half_pound_goes_up__0_5_to_1 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__0_5_to_1)
An exact half pound of deduction goes up, whatever the number before it. ... FAIL
test_R07_exact_half_pound_goes_up__1_5_to_2 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__1_5_to_2)
An exact half pound of deduction goes up, whatever the number before it. ... ok
test_R07_exact_half_pound_goes_up__2_5_to_3 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__2_5_to_3)
An exact half pound of deduction goes up, whatever the number before it. ... FAIL
test_R07_exact_half_pound_goes_up__38_5_to_39 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__38_5_to_39)
An exact half pound of deduction goes up, whatever the number before it. ... FAIL
test_R07_exact_half_pound_goes_up__45_5_to_46 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__45_5_to_46)
An exact half pound of deduction goes up, whatever the number before it. ... ok
test_R07_exact_half_pound_goes_up__4_5_to_5 (tests.test_2_weights.Deductions.test_R07_exact_half_pound_goes_up__4_5_to_5)
An exact half pound of deduction goes up, whatever the number before it. ... FAIL
test_R07_other_fractions_go_to_the_nearest_pound__0_4_to_0 (tests.test_2_weights.Deductions.test_R07_other_fractions_go_to_the_nearest_pound__0_4_to_0)
Below the half goes down, above the half goes up. ... ok
test_R07_other_fractions_go_to_the_nearest_pound__0_6_to_1 (tests.test_2_weights.Deductions.test_R07_other_fractions_go_to_the_nearest_pound__0_6_to_1)
Below the half goes down, above the half goes up. ... ok
test_R07_other_fractions_go_to_the_nearest_pound__2_49_to_2 (tests.test_2_weights.Deductions.test_R07_other_fractions_go_to_the_nearest_pound__2_49_to_2)
Below the half goes down, above the half goes up. ... ok
test_R07_other_fractions_go_to_the_nearest_pound__2_505_to_3 (tests.test_2_weights.Deductions.test_R07_other_fractions_go_to_the_nearest_pound__2_505_to_3)
Below the half goes down, above the half goes up. ... ok
test_R07_other_fractions_go_to_the_nearest_pound__68_97_to_69 (tests.test_2_weights.Deductions.test_R07_other_fractions_go_to_the_nearest_pound__68_97_to_69)
Below the half goes down, above the half goes up. ... ok
test_R08_adding_a_line_writes_only_that_line (tests.test_2_weights.Net.test_R08_adding_a_line_writes_only_that_line)
Stock, drawer and the ticket itself do not move until posting. ... ok
test_R08_commodity_is_refused__inactive (tests.test_2_weights.Net.test_R08_commodity_is_refused__inactive)
LTIRON is inactive in the seed data, GOLD does not exist. ... ok
test_R08_commodity_is_refused__unknown (tests.test_2_weights.Net.test_R08_commodity_is_refused__unknown)
LTIRON is inactive in the seed data, GOLD does not exist. ... ok
test_R08_line_is_written_as_weighed (tests.test_2_weights.Net.test_R08_line_is_written_as_weighed)
Net = gross less tare less deduction, and the line keeps what was entered. ... ok
test_R08_line_on_a_posted_ticket_is_refused (tests.test_2_weights.Net.test_R08_line_on_a_posted_ticket_is_refused)
Lines can be added only to an open ticket. ... ok
test_R08_line_on_a_voided_ticket_is_refused (tests.test_2_weights.Net.test_R08_line_on_a_voided_ticket_is_refused)
Lines can be added only to an open ticket. ... ok
test_R08_no_deduction (tests.test_2_weights.Net.test_R08_no_deduction)
Without a deduction the net is gross less tare. ... ok
test_R04_R05_gross_equal_to_the_stored_tare_is_refused (tests.test_2_weights.StoredTare.test_R04_R05_gross_equal_to_the_stored_tare_is_refused)
Gross must be more than tare, also when the tare is the stored one. ... ok
test_R05_entered_tare_wins__even_when_it_is_0 (tests.test_2_weights.StoredTare.test_R05_entered_tare_wins__even_when_it_is_0)
An entered tare always wins, and needs no stored one. ... ok
test_R05_entered_tare_wins__over_a_good_stored_tare (tests.test_2_weights.StoredTare.test_R05_entered_tare_wins__over_a_good_stored_tare)
An entered tare always wins, and needs no stored one. ... ok
test_R05_entered_tare_wins__over_an_old_stored_tare (tests.test_2_weights.StoredTare.test_R05_entered_tare_wins__over_an_old_stored_tare)
An entered tare always wins, and needs no stored one. ... ok
test_R05_entered_tare_wins__without_a_truck (tests.test_2_weights.StoredTare.test_R05_entered_tare_wins__without_a_truck)
An entered tare always wins, and needs no stored one. ... ok
test_R05_floor_scale_tare_0_is_good (tests.test_2_weights.StoredTare.test_R05_floor_scale_tare_0_is_good)
0 is allowed on the floor scale. ... ok
test_R05_floor_scale_without_tare_is_refused__even_with_a_truck (tests.test_2_weights.StoredTare.test_R05_floor_scale_without_tare_is_refused__even_with_a_truck)
On the floor scale the tare must be entered. ... ok
test_R05_floor_scale_without_tare_is_refused__without_a_truck (tests.test_2_weights.StoredTare.test_R05_floor_scale_without_tare_is_refused__without_a_truck)
On the floor scale the tare must be entered. ... ok
test_R05_no_tare_and_no_truck_is_refused (tests.test_2_weights.StoredTare.test_R05_no_tare_and_no_truck_is_refused)
There is no stored tare to fall back on. ... ok
test_R05_old_stored_tare_is_refused__day_134 (tests.test_2_weights.StoredTare.test_R05_old_stored_tare_is_refused__day_134)
No tare entered and the stored one is more than 90 days old. ... ok
test_R05_old_stored_tare_is_refused__day_91 (tests.test_2_weights.StoredTare.test_R05_old_stored_tare_is_refused__day_91)
No tare entered and the stored one is more than 90 days old. ... ok
test_R05_old_stored_tare_is_refused__day_91_other_truck (tests.test_2_weights.StoredTare.test_R05_old_stored_tare_is_refused__day_91_other_truck)
No tare entered and the stored one is more than 90 days old. ... ok
test_R05_stored_tare_is_used__day_89 (tests.test_2_weights.StoredTare.test_R05_stored_tare_is_used__day_89)
No tare entered: the truck's stored tare, good through day 90. ... ok
test_R05_stored_tare_is_used__day_90 (tests.test_2_weights.StoredTare.test_R05_stored_tare_is_used__day_90)
No tare entered: the truck's stored tare, good through day 90. ... ok
test_R05_stored_tare_is_used__day_90_at_2359 (tests.test_2_weights.StoredTare.test_R05_stored_tare_is_used__day_90_at_2359)
No tare entered: the truck's stored tare, good through day 90. ... ok
test_R05_stored_tare_is_used__day_90_other_truck (tests.test_2_weights.StoredTare.test_R05_stored_tare_is_used__day_90_other_truck)
No tare entered: the truck's stored tare, good through day 90. ... ok
test_R05_stored_tare_is_used__same_day (tests.test_2_weights.StoredTare.test_R05_stored_tare_is_used__same_day)
No tare entered: the truck's stored tare, good through day 90. ... ok
test_R04_weight_is_good__F_at_capacity (tests.test_2_weights.Weights.test_R04_weight_is_good__F_at_capacity)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__F_net_of_1_lb (tests.test_2_weights.Weights.test_R04_weight_is_good__F_net_of_1_lb)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__F_one_lb_under_capacity (tests.test_2_weights.Weights.test_R04_weight_is_good__F_one_lb_under_capacity)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__F_reads_in_single_pounds (tests.test_2_weights.Weights.test_R04_weight_is_good__F_reads_in_single_pounds)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__T_at_capacity (tests.test_2_weights.Weights.test_R04_weight_is_good__T_at_capacity)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__T_net_of_one_division (tests.test_2_weights.Weights.test_R04_weight_is_good__T_net_of_one_division)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__T_one_division_under_capacity (tests.test_2_weights.Weights.test_R04_weight_is_good__T_one_division_under_capacity)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_good__T_tare_0 (tests.test_2_weights.Weights.test_R04_weight_is_good__T_tare_0)
Weights at the edge of what the scale can read are accepted. ... ok
test_R04_weight_is_refused__F_1_lb_over_capacity (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_1_lb_over_capacity)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_fraction_in_gross (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_fraction_in_gross)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_fraction_in_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_fraction_in_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_gross_equals_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_gross_equals_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_gross_under_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_gross_under_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_negative_gross (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_negative_gross)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__F_negative_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__F_negative_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_gross_1_lb_off (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_gross_1_lb_off)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_gross_equals_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_gross_equals_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_gross_not_in_20s (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_gross_not_in_20s)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_gross_under_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_gross_under_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_negative_tare (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_negative_tare)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_one_division_over_capacity (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_one_division_over_capacity)
Anything else is E-WEIGHT. ... ok
test_R04_weight_is_refused__T_tare_not_in_20s (tests.test_2_weights.Weights.test_R04_weight_is_refused__T_tare_not_in_20s)
Anything else is E-WEIGHT. ... ok
test_R09_unit__CWT_100_lb (tests.test_3_pricing.Pricing.test_R09_unit__CWT_100_lb)
The price is per pound, hundredweight, net ton or gross ton. ... ok
test_R09_unit__GT_2240_lb (tests.test_3_pricing.Pricing.test_R09_unit__GT_2240_lb)
The price is per pound, hundredweight, net ton or gross ton. ... ok
test_R09_unit__LB (tests.test_3_pricing.Pricing.test_R09_unit__LB)
The price is per pound, hundredweight, net ton or gross ton. ... ok
test_R09_unit__NT_2000_lb (tests.test_3_pricing.Pricing.test_R09_unit__NT_2000_lb)
The price is per pound, hundredweight, net ton or gross ton. ... ok
test_R10_group_price_that_starts_later__in_effect (tests.test_3_pricing.Pricing.test_R10_group_price_that_starts_later__in_effect)
STD is used while the group's only price is still in the future. ... ok
test_R10_group_price_that_starts_later__not_yet_in_effect (tests.test_3_pricing.Pricing.test_R10_group_price_that_starts_later__not_yet_in_effect)
STD is used while the group's only price is still in the future. ... ok
test_R10_no_price_at_all_is_refused (tests.test_3_pricing.Pricing.test_R10_no_price_at_all_is_refused)
CATCON has no price in any group. ... ok
test_R10_no_price_before_the_first_one_is_refused (tests.test_3_pricing.Pricing.test_R10_no_price_before_the_first_one_is_refused)
The first ALCAN price starts 2 March. ... ok
test_R10_price_is__STD_when_IND_has_none (tests.test_3_pricing.Pricing.test_R10_price_is__STD_when_IND_has_none)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__STD_when_the_group_has_none (tests.test_3_pricing.Pricing.test_R10_price_is__STD_when_the_group_has_none)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__day_before_a_change (tests.test_3_pricing.Pricing.test_R10_price_is__day_before_a_change)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__day_before_a_listed_future_price (tests.test_3_pricing.Pricing.test_R10_price_is__day_before_a_listed_future_price)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__day_of_a_change (tests.test_3_pricing.Pricing.test_R10_price_is__day_of_a_change)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__first_day_of_that_price (tests.test_3_pricing.Pricing.test_R10_price_is__first_day_of_that_price)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__first_price_ever (tests.test_3_pricing.Pricing.test_R10_price_is__first_price_ever)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__long_after_the_last_change (tests.test_3_pricing.Pricing.test_R10_price_is__long_after_the_last_change)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__older_group_price_beats_newer_STD (tests.test_3_pricing.Pricing.test_R10_price_is__older_group_price_beats_newer_STD)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__older_group_price_per_ton_beats_newer_STD (tests.test_3_pricing.Pricing.test_R10_price_is__older_group_price_per_ton_beats_newer_STD)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__older_higher_group_price_beats_newer_STD (tests.test_3_pricing.Pricing.test_R10_price_is__older_higher_group_price_beats_newer_STD)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__own_group_DLR (tests.test_3_pricing.Pricing.test_R10_price_is__own_group_DLR)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_is__own_group_IND (tests.test_3_pricing.Pricing.test_R10_price_is__own_group_IND)
Newest price on or before the opening day; own group first, STD only if none. ... ok
test_R10_price_of_the_opening_day_when_posted_later (tests.test_3_pricing.Pricing.test_R10_price_of_the_opening_day_when_posted_later)
Opened 12 April (58 cents), posted 13 April (61 cents). ... ok
test_R11_line_rounds_to_the_cent__1030_5_up_CWT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__1030_5_up_CWT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__1331_475_down_NT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__1331_475_down_NT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__194_46_down_GT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__194_46_down_GT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__216_5_up_NT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__216_5_up_NT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__247_5_up_GT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__247_5_up_GT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__300_54_up_GT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__300_54_up_GT)
Nearest cent, half a cent going up. ... ok
test_R11_line_rounds_to_the_cent__742_5_up_GT (tests.test_3_pricing.Pricing.test_R11_line_rounds_to_the_cent__742_5_up_GT)
Nearest cent, half a cent going up. ... ok
test_R11_total_is_the_sum_of_the_rounded_lines__rounded_down (tests.test_3_pricing.Pricing.test_R11_total_is_the_sum_of_the_rounded_lines__rounded_down)
The lines are rounded first, then added. ... ok
test_R11_total_is_the_sum_of_the_rounded_lines__rounded_up (tests.test_3_pricing.Pricing.test_R11_total_is_the_sum_of_the_rounded_lines__rounded_up)
The lines are rounded first, then added. ... ok
test_R14_no_limit_by__ACH (tests.test_4_paying.CashLimits.test_R14_no_limit_by__ACH)
300 lb of CU1 is 141300 cents: over both limits, but not in cash. ... ok
test_R14_no_limit_by__CHECK (tests.test_4_paying.CashLimits.test_R14_no_limit_by__CHECK)
300 lb of CU1 is 141300 cents: over both limits, but not in cash. ... ok
test_R14_restricted_limit_is_for_the_whole_ticket (tests.test_4_paying.CashLimits.test_R14_restricted_limit_is_for_the_whole_ticket)
$4.71 of copper makes the $100 limit apply to the $146.00 of brass too. ... ok
test_R14_restricted_total_over_100_is_refused_in_cash__total_100_01 (tests.test_4_paying.CashLimits.test_R14_restricted_total_over_100_is_refused_in_cash__total_100_01)
One cent over is over, even when the payout would round down to the limit. ... FAIL
test_R14_restricted_total_over_100_is_refused_in_cash__total_100_02 (tests.test_4_paying.CashLimits.test_R14_restricted_total_over_100_is_refused_in_cash__total_100_02)
One cent over is over, even when the payout would round down to the limit. ... FAIL
test_R14_restricted_total_over_100_is_refused_in_cash__total_100_03 (tests.test_4_paying.CashLimits.test_R14_restricted_total_over_100_is_refused_in_cash__total_100_03)
One cent over is over, even when the payout would round down to the limit. ... ok
test_R14_restricted_total_up_to_100_is_paid_in_cash__total_100_00 (tests.test_4_paying.CashLimits.test_R14_restricted_total_up_to_100_is_paid_in_cash__total_100_00)
A total equal to the restricted limit may be paid in cash. ... ok
test_R14_restricted_total_up_to_100_is_paid_in_cash__total_99_98_pays_100_00 (tests.test_4_paying.CashLimits.test_R14_restricted_total_up_to_100_is_paid_in_cash__total_99_98_pays_100_00)
A total equal to the restricted limit may be paid in cash. ... ok
test_R14_total_over_1000_is_refused_in_cash__total_1000_01 (tests.test_4_paying.CashLimits.test_R14_total_over_1000_is_refused_in_cash__total_1000_01)
One cent over is over, even when the payout would round down to the limit. ... FAIL
test_R14_total_over_1000_is_refused_in_cash__total_1000_02 (tests.test_4_paying.CashLimits.test_R14_total_over_1000_is_refused_in_cash__total_1000_02)
One cent over is over, even when the payout would round down to the limit. ... FAIL
test_R14_total_over_1000_is_refused_in_cash__total_1000_03 (tests.test_4_paying.CashLimits.test_R14_total_over_1000_is_refused_in_cash__total_1000_03)
One cent over is over, even when the payout would round down to the limit. ... ok
test_R14_total_up_to_1000_is_paid_in_cash__total_1000_00 (tests.test_4_paying.CashLimits.test_R14_total_up_to_1000_is_paid_in_cash__total_1000_00)
A total equal to the limit may be paid in cash. ... ok
test_R14_total_up_to_1000_is_paid_in_cash__total_999_98_pays_1000_00 (tests.test_4_paying.CashLimits.test_R14_total_up_to_1000_is_paid_in_cash__total_999_98_pays_1000_00)
A total equal to the limit may be paid in cash. ... ok
test_R16_empty_drawer_does_not_stop__ACH (tests.test_4_paying.Drawer.test_R16_empty_drawer_does_not_stop__ACH)
Only cash comes out of the drawer. ... ok
test_R16_empty_drawer_does_not_stop__CHECK (tests.test_4_paying.Drawer.test_R16_empty_drawer_does_not_stop__CHECK)
Only cash comes out of the drawer. ... ok
test_R16_enough_cash__one_nickel_left (tests.test_4_paying.Drawer.test_R16_enough_cash__one_nickel_left)
A payout may take the drawer to exactly zero. ... ok
test_R16_enough_cash__payout_equal_to_the_drawer (tests.test_4_paying.Drawer.test_R16_enough_cash__payout_equal_to_the_drawer)
A payout may take the drawer to exactly zero. ... ok
test_R16_enough_cash__total_4998_pays_5000 (tests.test_4_paying.Drawer.test_R16_enough_cash__total_4998_pays_5000)
A payout may take the drawer to exactly zero. ... ok
test_R16_enough_cash__total_5002_pays_5000 (tests.test_4_paying.Drawer.test_R16_enough_cash__total_5002_pays_5000)
A payout may take the drawer to exactly zero. ... ok
test_R16_not_enough_cash_is_refused__drawer_empty (tests.test_4_paying.Drawer.test_R16_not_enough_cash_is_refused__drawer_empty)
The drawer may not go below zero. ... ok
test_R16_not_enough_cash_is_refused__drawer_one_cent_short (tests.test_4_paying.Drawer.test_R16_not_enough_cash_is_refused__drawer_one_cent_short)
The drawer may not go below zero. ... ok
test_R16_not_enough_cash_is_refused__total_fits_but_rounded_payout_does_not (tests.test_4_paying.Drawer.test_R16_not_enough_cash_is_refused__total_fits_but_rounded_payout_does_not)
The drawer may not go below zero. ... ok
test_R16_second_ticket_sees_what_the_first_one_left (tests.test_4_paying.Drawer.test_R16_second_ticket_sees_what_the_first_one_left)
Drawer 6000: the first 5000 is paid, the second is refused. ... ok
test_R15_cash_total__ending_0 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_0)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_1 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_1)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_2 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_2)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_3 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_3)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_4 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_4)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_5 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_5)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_6 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_6)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_7 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_7)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_8 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_8)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_cash_total__ending_9 (tests.test_4_paying.NickelRounding.test_R15_cash_total__ending_9)
1 and 2 cents go down, 3 and 4 go up; rounding is payout less total. ... ok
test_R15_not_rounded__ACH_ending_1 (tests.test_4_paying.NickelRounding.test_R15_not_rounded__ACH_ending_1)
Check and ACH pay the exact total with rounding 0. ... ok
test_R15_not_rounded__ACH_ending_4 (tests.test_4_paying.NickelRounding.test_R15_not_rounded__ACH_ending_4)
Check and ACH pay the exact total with rounding 0. ... ok
test_R15_not_rounded__CHECK_ending_2 (tests.test_4_paying.NickelRounding.test_R15_not_rounded__CHECK_ending_2)
Check and ACH pay the exact total with rounding 0. ... ok
test_R15_not_rounded__CHECK_ending_3 (tests.test_4_paying.NickelRounding.test_R15_not_rounded__CHECK_ending_3)
Check and ACH pay the exact total with rounding 0. ... ok
test_R12_method_is_good__ACH (tests.test_4_paying.PayMethods.test_R12_method_is_good__ACH)
CASH, CHECK and ACH are the pay methods. ... ok
test_R12_method_is_good__CASH (tests.test_4_paying.PayMethods.test_R12_method_is_good__CASH)
CASH, CHECK and ACH are the pay methods. ... ok
test_R12_method_is_good__CHECK (tests.test_4_paying.PayMethods.test_R12_method_is_good__CHECK)
CASH, CHECK and ACH are the pay methods. ... ok
test_R12_other_method_is_refused__CARD (tests.test_4_paying.PayMethods.test_R12_other_method_is_refused__CARD)
Anything else is E-PAYMETHOD. ... ok
test_R12_other_method_is_refused__blank (tests.test_4_paying.PayMethods.test_R12_other_method_is_refused__blank)
Anything else is E-PAYMETHOD. ... ok
test_R12_other_method_is_refused__lower_case (tests.test_4_paying.PayMethods.test_R12_other_method_is_refused__lower_case)
Anything else is E-PAYMETHOD. ... ok
test_R12_other_method_is_refused__none (tests.test_4_paying.PayMethods.test_R12_other_method_is_refused__none)
Anything else is E-PAYMETHOD. ... ok
test_R13_half_an_id_is_refused__expiry_without_number (tests.test_4_paying.RestrictedNeedsID.test_R13_half_an_id_is_refused__expiry_without_number)
Both the number and the expiry date must be on file. ... ok
test_R13_half_an_id_is_refused__number_without_expiry (tests.test_4_paying.RestrictedNeedsID.test_R13_half_an_id_is_refused__number_without_expiry)
Both the number and the expiry date must be on file. ... ok
test_R13_id_is_good__expired_by_the_posting_day (tests.test_4_paying.RestrictedNeedsID.test_R13_id_is_good__expired_by_the_posting_day)
The ID only has to be good on the day the ticket was opened. ... ok
test_R13_id_is_good__expires_on_the_opening_day (tests.test_4_paying.RestrictedNeedsID.test_R13_id_is_good__expires_on_the_opening_day)
The ID only has to be good on the day the ticket was opened. ... ok
test_R13_id_that_expired_the_day_before_is_refused (tests.test_4_paying.RestrictedNeedsID.test_R13_id_that_expired_the_day_before_is_refused)
Opened 15 May with an ID that expired 14 May. ... ok
test_R13_no_id_is_refused__ACH (tests.test_4_paying.RestrictedNeedsID.test_R13_no_id_is_refused__ACH)
No ID on file, whatever the pay method. ... ok
test_R13_no_id_is_refused__CASH (tests.test_4_paying.RestrictedNeedsID.test_R13_no_id_is_refused__CASH)
No ID on file, whatever the pay method. ... ok
test_R13_no_id_is_refused__CHECK (tests.test_4_paying.RestrictedNeedsID.test_R13_no_id_is_refused__CHECK)
No ID on file, whatever the pay method. ... ok
test_R13_restricted_on_the_last_line_still_needs_an_id (tests.test_4_paying.RestrictedNeedsID.test_R13_restricted_on_the_last_line_still_needs_an_id)
Any line counts, not only the first. ... ok
test_R13_unrestricted_needs_no_id (tests.test_4_paying.RestrictedNeedsID.test_R13_unrestricted_needs_no_id)
The same customer can sell cans. ... ok
test_R21_after_every_posting (tests.test_5_posting.BooksAgree.test_R21_after_every_posting)
Cash that rounds down, cash that rounds up, check, ACH, same commodity twice. ... ok
test_R21_on_a_fresh_yard (tests.test_5_posting.BooksAgree.test_R21_on_a_fresh_yard)
The opening figures agree before anything happens. ... ok
test_R17_audit_log (tests.test_5_posting.CashTicket.test_R17_audit_log)
One POST row. ... ok
test_R17_cash_drawer (tests.test_5_posting.CashTicket.test_R17_cash_drawer)
The payout, not the total, comes out: 750000 - 22450. ... ok
test_R17_inventory (tests.test_5_posting.CashTicket.test_R17_inventory)
On hand goes up by the net: ALCAN 8215 + 100 + 110 + 57, BRS 4385 + 42. ... ok
test_R17_inventory_moves (tests.test_5_posting.CashTicket.test_R17_inventory_moves)
One RECEIPT per line for the net weight, also when a commodity comes twice. ... ok
test_R17_nothing_else_changes (tests.test_5_posting.CashTicket.test_R17_nothing_else_changes)
Other tickets, other stock and the reference tables stay as they were. ... ok
test_R17_payments (tests.test_5_posting.CashTicket.test_R17_payments)
One PAID payment for the payout. ... ok
test_R17_returns_the_payout (tests.test_5_posting.CashTicket.test_R17_returns_the_payout)
post_ticket returns the payout in cents. ... ok
test_R17_ticket_lines (tests.test_5_posting.CashTicket.test_R17_ticket_lines)
Price and extension on each line; the weights stay as they were. ... ok
test_R17_tickets (tests.test_5_posting.CashTicket.test_R17_tickets)
Status, time, user, pay method and the three amounts. ... ok
test_R17_drawer_is_left_alone_by__ACH (tests.test_5_posting.CheckTicket.test_R17_drawer_is_left_alone_by__ACH)
Only cash comes out of the drawer. ... ok
test_R17_drawer_is_left_alone_by__CHECK (tests.test_5_posting.CheckTicket.test_R17_drawer_is_left_alone_by__CHECK)
Only cash comes out of the drawer. ... ok
test_R17_material_is_received (tests.test_5_posting.CheckTicket.test_R17_material_is_received)
SHRED 412300 + 29400, HMS1 286140 + 20000. ... ok
test_R17_payment_and_ticket_by__ACH (tests.test_5_posting.CheckTicket.test_R17_payment_and_ticket_by__ACH)
The exact total is paid, with rounding 0. ... ok
test_R17_payment_and_ticket_by__CHECK (tests.test_5_posting.CheckTicket.test_R17_payment_and_ticket_by__CHECK)
The exact total is paid, with rounding 0. ... ok
test_R17_posting_a_voided_ticket_is_refused (tests.test_5_posting.OnlyOpenTicketsPost.test_R17_posting_a_voided_ticket_is_refused)
A voided ticket cannot be posted again. ... ok
test_R17_posting_an_empty_ticket_is_refused (tests.test_5_posting.OnlyOpenTicketsPost.test_R17_posting_an_empty_ticket_is_refused)
At least one line is needed. ... ok
test_R17_posting_twice_is_refused (tests.test_5_posting.OnlyOpenTicketsPost.test_R17_posting_twice_is_refused)
A posted ticket cannot be posted again. ... ok
test_R21_after_voiding_a__cash_ticket_that_rounded_down (tests.test_6_voiding.BooksAgreeAfterVoid.test_R21_after_voiding_a__cash_ticket_that_rounded_down)
Another ticket is posted, this one is posted and voided, then the books are checked. ... FAIL
test_R21_after_voiding_a__cash_ticket_that_rounded_up (tests.test_6_voiding.BooksAgreeAfterVoid.test_R21_after_voiding_a__cash_ticket_that_rounded_up)
Another ticket is posted, this one is posted and voided, then the books are checked. ... FAIL
test_R21_after_voiding_a__cash_ticket_without_rounding (tests.test_6_voiding.BooksAgreeAfterVoid.test_R21_after_voiding_a__cash_ticket_without_rounding)
Another ticket is posted, this one is posted and voided, then the books are checked. ... ok
test_R21_after_voiding_a__check_ticket (tests.test_6_voiding.BooksAgreeAfterVoid.test_R21_after_voiding_a__check_ticket)
Another ticket is posted, this one is posted and voided, then the books are checked. ... ok
test_R21_after_voiding_a__same_commodity_twice (tests.test_6_voiding.BooksAgreeAfterVoid.test_R21_after_voiding_a__same_commodity_twice)
Another ticket is posted, this one is posted and voided, then the books are checked. ... ok
test_R20_drawer_gets_back_the_payout_of_a_ticket__that_rounded_down (tests.test_6_voiding.VoidSpecialCases.test_R20_drawer_gets_back_the_payout_of_a_ticket__that_rounded_down)
The cash that was paid out goes back, not the total before rounding. ... FAIL
test_R20_drawer_gets_back_the_payout_of_a_ticket__that_rounded_up (tests.test_6_voiding.VoidSpecialCases.test_R20_drawer_gets_back_the_payout_of_a_ticket__that_rounded_up)
The cash that was paid out goes back, not the total before rounding. ... FAIL
test_R20_drawer_is_left_alone_for__ACH (tests.test_6_voiding.VoidSpecialCases.test_R20_drawer_is_left_alone_for__ACH)
No cash went out, so none comes back. ... ok
test_R20_drawer_is_left_alone_for__CHECK (tests.test_6_voiding.VoidSpecialCases.test_R20_drawer_is_left_alone_for__CHECK)
No cash went out, so none comes back. ... ok
test_R20_on_hand_may_go_below_zero (tests.test_6_voiding.VoidSpecialCases.test_R20_on_hand_may_go_below_zero)
All but 10 lb of BRS has shipped when the 42 lb ticket is voided. ... ok
test_R20_rounded_ticket_keeps_its_figures__rounded_down (tests.test_6_voiding.VoidSpecialCases.test_R20_rounded_ticket_keeps_its_figures__rounded_down)
Total, rounding, payout and payment amount stay as they were. ... ok
test_R20_rounded_ticket_keeps_its_figures__rounded_up (tests.test_6_voiding.VoidSpecialCases.test_R20_rounded_ticket_keeps_its_figures__rounded_up)
Total, rounding, payout and payment amount stay as they were. ... ok
test_R20_same_commodity_twice_goes_back_to_the_start (tests.test_6_voiding.VoidSpecialCases.test_R20_same_commodity_twice_goes_back_to_the_start)
Two HMS1 loads of 20,000 and 16,000 lb on one ticket, then voided. ... FAIL
test_R20_same_commodity_twice_one_void_move_per_line (tests.test_6_voiding.VoidSpecialCases.test_R20_same_commodity_twice_one_void_move_per_line)
Lines of 110, 42 and 57 lb, the first and last both ALCAN. ... FAIL
test_R20_audit_log (tests.test_6_voiding.VoidedCashTicket.test_R20_audit_log)
The POST row stays and one VOID row is added. ... ok
test_R20_cash_drawer (tests.test_6_voiding.VoidedCashTicket.test_R20_cash_drawer)
750000 less the 6100 of the other ticket; the 19850 is back. ... ok
test_R20_inventory (tests.test_6_voiding.VoidedCashTicket.test_R20_inventory)
Back to before: ALCAN 8215 + 100 from the other ticket, BRS 4385. ... ok
test_R20_inventory_moves (tests.test_6_voiding.VoidedCashTicket.test_R20_inventory_moves)
The receipts stay and one VOID per line is added for minus the net. ... ok
test_R20_nothing_is_deleted_and_nothing_else_changes (tests.test_6_voiding.VoidedCashTicket.test_R20_nothing_is_deleted_and_nothing_else_changes)

… (the rest is in the original file)
```

## yardticket\_tests\_3.4.zip

[Open the file](output/yardticket_tests_3.4.zip) · ZIP archive, 43 KB

```
yardticket_tests_3.4/README.txt  (3,610 bytes)
yardticket_tests_3.4/run_tests.py  (5,317 bytes)
yardticket_tests_3.4/seed_yard.sql  (6,082 bytes)
yardticket_tests_3.4/brunot/expected_end.csv  (638 bytes)
yardticket_tests_3.4/brunot/expected_lines.csv  (7,767 bytes)
yardticket_tests_3.4/brunot/work_out_expected.py  (6,921 bytes)
yardticket_tests_3.4/brunot/baseline_3.3_tickets.csv  (9,307 bytes)
yardticket_tests_3.4/tests/test_9_brunot.py  (8,951 bytes)
yardticket_tests_3.4/tests/test_2_weights.py  (11,957 bytes)
yardticket_tests_3.4/tests/test_8_tracker.py  (12,208 bytes)
yardticket_tests_3.4/tests/test_7_refusals.py  (6,045 bytes)
yardticket_tests_3.4/tests/test_6_voiding.py  (11,937 bytes)
yardticket_tests_3.4/tests/test_5_posting.py  (8,762 bytes)
yardticket_tests_3.4/tests/test_4_paying.py  (11,603 bytes)
yardticket_tests_3.4/tests/test_3_pricing.py  (5,971 bytes)
yardticket_tests_3.4/tests/test_1_opening.py  (5,702 bytes)
yardticket_tests_3.4/tests/support.py  (11,301 bytes)
yardticket_tests_3.4/tests/__init__.py  (0 bytes)
```
