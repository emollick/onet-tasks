-- 04_metadata.sql   One row per table and view, one row per column. The load stops if this and the database ever disagree.

INSERT INTO md_object (object_name, object_type_text, purpose_text, grain_text, source_text) VALUES
  ('source_system', 'table', 'Names the systems extracts come from and when hold changes began to be logged there', 'One source system', '02_reference.sql, from the yard schema notes'),
  ('load_batch', 'table', 'Register of extracts loaded', 'One extract', 'load_extract.py'),
  ('load_file', 'table', 'What each extract contained, with a fingerprint of each file', 'One file in one extract', 'load_extract.py'),
  ('customer', 'table', 'The customers this database accepts. Rows for any other are refused', 'One customer', '02_reference.sql'),
  ('vin_prefix', 'table', 'Manufacturer identifiers each customer builds under, so that a misread VIN can still be placed', 'One three-character VIN prefix', '02_reference.sql'),
  ('port', 'table', 'Port names', 'One port', '02_reference.sql, UN/LOCODE'),
  ('time_zone', 'table', 'Clocks on which a day can be closed', 'One time zone', '02_reference.sql'),
  ('time_zone_offset', 'table', 'Offset from UTC, so local dates can be worked out inside the database', 'One change of offset in one time zone', '02_reference.sql, US daylight saving rule through 2034'),
  ('terminal', 'table', 'Terminals, each with its own clock', 'One vehicle terminal', '02_reference.sql'),
  ('calendar_day', 'table', 'Every date, so that storage days can be listed', 'One calendar date', '02_reference.sql, 2026 to 2034'),
  ('market_spec', 'table', 'Markets vehicles are built for and whether their VINs carry a check digit', 'One market', '02_reference.sql, from the manifest codes'),
  ('order_type', 'table', 'Order types', 'One order type', '02_reference.sql, from the yard schema notes'),
  ('size_class', 'table', 'Size classes of Schedule C', 'One size class', 'Tariff file'),
  ('model', 'table', 'Vehicle models', 'One model', 'Manifest and tariff files'),
  ('voyage', 'table', 'Vessel arrivals', 'One voyage', 'voyage_manifest.csv'),
  ('unit', 'table', 'Vehicles consigned to the customer', 'One vehicle', 'voyage_manifest.csv'),
  ('event_code', 'table', 'What each kind of yard event does: put a unit on the terminal, take it off, cancel, correct a VIN, or none of these', 'One kind of yard event', '02_reference.sql, from yard.event_code'),
  ('yard_event', 'table', 'The yard record exactly as written. Mistakes stay; later rows cancel or correct them', 'One event row in the yard system', 'yard_event.csv'),
  ('party', 'table', 'Who can answer for a hold', 'One party', '02_reference.sql, from the yard schema notes'),
  ('hold_code', 'table', 'Reasons for holding a unit', 'One hold code', '02_reference.sql, from yard.hold_code'),
  ('hold', 'table', 'The part of a hold that does not change', 'One hold ever placed, deleted ones included', 'hold.csv; deleted holds from hold_audit.csv'),
  ('hold_version', 'table', 'Every state each hold has been in and when that state was recorded, so that past records can be rebuilt', 'One state of one hold, from the moment it was recorded until the next row for that hold', 'hold.csv and hold_audit.csv'),
  ('storage_rate', 'table', 'Schedule C rates, every version kept', 'One tier of one rate set for one size class', 'storage_tariff.xlsx, sheet storage_rate'),
  ('free_time', 'table', 'Free time allowances, every version kept', 'One allowance for one size class from one date', 'storage_tariff.xlsx, sheet free_time'),
  ('model_class', 'table', 'Size class of each model, every version kept', 'One assignment of one model from one date', 'storage_tariff.xlsx, sheet model_class'),
  ('excluded_party', 'table', 'Whether a party''s open hold makes the day an Excluded Day (agreement 6.4)', 'One ruling for one party from one date', '02_reference.sql, VSA-2024-017 s.6.4'),
  ('reentry_window', 'table', 'Hours within which a returning unit continues its receipt (agreement 6.2)', 'One setting from one date', '02_reference.sql, VSA-2024-017 s.6.2'),
  ('charge_type', 'table', 'Kinds of charge', 'One kind of charge', '02_reference.sql, from the invoice register'),
  ('invoice_line', 'table', 'Invoice lines exactly as issued. Cannot be changed, removed or added to once the invoice is in', 'One line of one issued invoice', 'Invoice file, sheet Lines'),
  ('invoice_line_tier', 'table', 'Days in each rate tier on an invoice line, exactly as issued', 'One tier with days on one invoice line', 'Invoice file, sheet Lines'),
  ('invoice', 'table', 'Invoices exactly as issued', 'One issued invoice', 'Invoice file, sheet Register'),
  ('memo', 'table', 'Credit and debit memos issued against invoices (agreement 7.2)', 'One memo', 'Entered by Finance when a memo is issued'),
  ('as_of_point', 'table', 'Past moments a user wants to look back to. Empty until someone adds one', 'One chosen moment', 'Entered by users through v_as_of_point'),
  ('difference_cause', 'table', 'Reasons a charge can differ from its invoice line, in the order they are separated', 'One cause', '02_reference.sql'),
  ('md_object', 'table', 'Describes every table and view', 'One table or view', '04_metadata.sql'),
  ('md_column', 'table', 'Describes every column of every table and view', 'One column of one table or view', '04_metadata.sql'),
  ('v_calc_as_of', 'view', 'Working view. Lists every moment the charge is worked out for and what is taken as known at it', 'One moment: today, a chosen point, an invoice cut-off, or a step between an invoice and today', 'as_of_point, invoice, load_batch'),
  ('v_calc_cancelled_event', 'view', 'Working view. Events cancelled at each moment, after VOIDs that were themselves voided', 'One cancelled event at one moment', 'yard_event'),
  ('v_calc_vin_correction', 'view', 'Working view. The VIN correction in force for each corrected event', 'One corrected event at one moment', 'yard_event'),
  ('v_calc_gate_event', 'view', 'Working view. Arrivals and departures that count, under the right VIN', 'One arrival or departure at one moment', 'yard_event'),
  ('v_calc_stay', 'view', 'Working view. Unbroken times on the terminal, grouped into receipts', 'One unbroken stay of one unit at one moment', 'v_calc_gate_event, reentry_window'),
  ('v_calc_model_class', 'view', 'Working view. Size class of each model with first and last day', 'One assignment in force at one moment', 'model_class'),
  ('v_calc_free_time', 'view', 'Working view. Free time with first and last day', 'One allowance in force at one moment', 'free_time'),
  ('v_calc_storage_rate', 'view', 'Working view. Rate tiers with first and last day', 'One rate tier in force at one moment', 'storage_rate'),
  ('v_calc_excluded_party', 'view', 'Working view. Excluding parties with first and last day', 'One ruling in force at one moment', 'excluded_party'),
  ('v_calc_hold', 'view', 'Working view. Holds in the state recorded by each moment', 'One hold at one moment, deleted holds left out', 'hold, hold_version'),
  ('v_calc_receipt', 'view', 'Working view. Receipts with the free time fixed for each', 'One receipt at one moment', 'v_calc_stay, v_calc_model_class, v_calc_free_time'),
  ('v_calc_spell', 'view', 'Working view. Stays cut to the days being reported', 'One stay at one moment', 'v_calc_stay'),
  ('v_calc_day', 'view', 'Working view. Storage days with the running count after free time', 'One unit on one storage day at one moment', 'v_calc_spell, v_calc_hold, v_calc_excluded_party, v_calc_receipt'),
  ('v_calc_charge', 'view', 'Working view. Storage days priced', 'One unit on one storage day at one moment', 'v_calc_day, v_calc_model_class, v_calc_storage_rate'),
  ('v_calc_month', 'view', 'Working view. Storage days and charge by receipt and month', 'One receipt in one month at one moment', 'v_calc_charge'),
  ('v_calc_late_record', 'view', 'Working view. Yard and hold records that arrived after an invoice cut-off and bear on its days', 'One late record for one invoice', 'yard_event, hold_version, invoice'),
  ('v_calc_late_terms', 'view', 'Working view. Agreement documents entered after an invoice cut-off that apply within its month', 'One invoice with new terms', 'Terms tables, invoice'),
  ('v_calc_step', 'view', 'Working view. Amount of each invoice line and receipt-month at each step from invoice to today', 'One receipt in one invoice month at one step', 'invoice_line, v_calc_month'),
  ('v_calc_difference', 'view', 'Working view. The same amounts side by side', 'One receipt in one invoice month', 'v_calc_step'),
  ('v_calc_late_list', 'view', 'Working view. Late records gathered into one text', 'One unit and cause on one invoice', 'v_calc_late_record'),
  ('v_unit', 'view', 'Vehicles with their codes spelled out', 'One vehicle', 'unit and its code tables'),
  ('v_yard_event', 'view', 'Yard events under the right VIN, in local time, with cancelled ones marked', 'One yard event', 'yard_event'),
  ('v_hold', 'view', 'Holds as they stand now', 'One hold that has not been deleted', 'v_calc_hold'),
  ('v_storage_rate', 'view', 'Rates with the first and last day each applies. Use it to look up the rate row that priced a day', 'One rate tier', 'v_calc_storage_rate'),
  ('v_stay', 'view', 'R1. When each unit was on the terminal. A unit was there at time T if in_local_ts <= T and out_local_ts is blank or later than T', 'One unbroken stay of one unit', 'v_calc_stay'),
  ('v_unit_status', 'view', 'R1. Where every unit stood, and what holds were open on it, at each chosen moment, on the records as they are now', 'One unit at one moment', 'v_stay logic, v_calc_hold, as_of_point'),
  ('v_terminal_count', 'view', 'F1. Units on the terminal at the close of any day, by model', 'One model at one terminal at the close of one day', 'v_calc_charge'),
  ('v_storage_day_as_of', 'view', 'R3 by day. v_storage_day on the records and terms held at a chosen moment or invoice cut-off. Always filter on as_of_cd', 'One unit on one storage day at one moment', 'v_calc_charge'),
  ('v_storage_day', 'view', 'R8. Every storage day with the yard events that put the unit there and the rate row that priced it. Includes March 2026, which is settled, because the day count runs on from it', 'One unit on one storage day', 'v_calc_charge'),
  ('v_storage_month_as_of', 'view', 'R3. v_storage_month on the records and terms held at a chosen moment or invoice cut-off. Always filter on as_of_cd', 'One receipt in one month at one moment', 'v_calc_month'),
  ('v_storage_month', 'view', 'R2. Days and charge on the records and agreement as they are now. The month of the newest extract is part-month', 'One receipt in one month', 'v_calc_month'),
  ('v_storage_month_tier', 'view', 'R2. Chargeable days and charge by rate tier, however many tiers there are', 'One rate row used by one receipt in one month', 'v_storage_day'),
  ('v_unit_month', 'view', 'R2. v_storage_month with a unit''s receipts added together', 'One unit in one month', 'v_storage_month'),
  ('v_storage_total', 'view', 'F2. R2 totals', 'One month', 'v_storage_month'),
  ('v_invoice_line', 'view', 'R4. Invoice lines exactly as issued', 'One line of one issued invoice', 'invoice_line, invoice_line_tier'),
  ('v_invoice_check', 'view', 'F3. Each invoice against the charge worked out from the records and terms held at its cut-off', 'One invoice', 'v_calc_difference'),
  ('v_difference_cause', 'view', 'R5. Each part of a difference and what caused it. A line with two causes has two rows', 'One cause on one invoice line, or on one receipt-month with no line', 'v_calc_difference, v_calc_late_list'),
  ('v_charge_difference', 'view', 'R5, F4. Every invoice line, and every receipt-month with a charge now but no line, against the charge now', 'One invoice line, or one receipt-month with no line', 'v_calc_difference, v_calc_late_list'),
  ('v_difference_summary', 'view', 'F4 totals by month and cause', 'One cause and kind of change on one invoice', 'v_difference_cause'),
  ('v_invoice_balance', 'view', 'What is left to settle on each invoice after memos', 'One invoice', 'invoice, memo, v_calc_month'),
  ('v_hold_day', 'view', 'R6 detail. Holds open at the close of each storage day', 'One hold on one unit at the close of one storage day', 'v_calc_charge, v_calc_hold'),
  ('v_hold_day_total', 'view', 'R6, F5. Hold days by month, quarter and year', 'One period in one breakdown, for one hold code, party, pair of the two, or in total', 'v_hold_day'),
  ('v_receipt', 'view', 'Receipts with arrival, final release and dwell', 'One receipt of one unit', 'v_stay, v_calc_receipt'),
  ('v_dwell', 'view', 'R7, F6. Average dwell by month, quarter and year', 'One period for one model, or for all models', 'v_receipt'),
  ('v_data_exception', 'view', 'Records no rule can settle. HPVS has to correct them at source', 'One exception', 'v_calc_gate_event, unit, v_calc_charge'),
  ('v_as_of_point', 'view', 'Chosen moments in local time. INSERT here to add one (as_of_cd, as_of_name, terminal_local_ts); the UTC time is worked out', 'One chosen moment', 'as_of_point');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('source_system', 'source_system_cd', 'Source system', 'code', 'Refers to source_system', 'Do not add'),
  ('source_system', 'source_system_name', 'Name of the source system', 'text', 'Typed in', 'Do not add'),
  ('source_system', 'hold_log_start_ts', 'When the source began logging hold changes. Earlier states are inferred', 'UTC timestamp', 'CHG-4471', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('load_batch', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add'),
  ('load_batch', 'source_system_cd', 'Source system', 'code', 'Refers to source_system', 'Do not add'),
  ('load_batch', 'extract_ts', 'When HPVS pulled the extract. Storage days are counted up to the last one closed before it', 'UTC timestamp', 'Given on the load command in Eastern time', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('load_file', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add'),
  ('load_file', 'file_name', 'File name', 'text', 'load_extract.py', 'Do not add'),
  ('load_file', 'row_qty', 'Data rows in the file', 'rows', 'load_extract.py', 'Adds up over files of one extract'),
  ('load_file', 'sha256_text', 'Fingerprint of the file, to recognize a repeat', 'hex text', 'SHA-256', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('customer', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('customer', 'cust_name', 'Customer name', 'text', 'Agreement', 'Do not add'),
  ('customer', 'report_from_dt', 'First date reported in month, hold-day and dwell views. Earlier months are settled', 'local date', 'Requirements rev 4, section 1', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('vin_prefix', 'wmi_cd', 'World manufacturer identifier: the first three characters of a VIN', 'code', 'ISO 3780; read from the manifest', 'Do not add'),
  ('vin_prefix', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('port', 'port_cd', 'Port', 'UN/LOCODE', 'Refers to port', 'Do not add'),
  ('port', 'port_name', 'Port name', 'text', 'UN/LOCODE list', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('time_zone', 'time_zone_cd', 'Time zone whose midnight closes a day', 'code', 'Refers to time_zone', 'Do not add'),
  ('time_zone', 'time_zone_name', 'Name of the time zone', 'text', 'Typed in', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('time_zone_offset', 'time_zone_cd', 'Time zone whose midnight closes a day', 'code', 'Refers to time_zone', 'Do not add'),
  ('time_zone_offset', 'offset_start_ts', 'Moment this offset begins. It runs until the next row for the zone', 'UTC timestamp', 'US daylight saving rule', 'Do not add'),
  ('time_zone_offset', 'utc_offset_minute_qty', 'Minutes to add to UTC to get local time', 'minutes', 'US daylight saving rule', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('terminal', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('terminal', 'terminal_name', 'Terminal name', 'text', 'Agreement 1.4', 'Do not add'),
  ('terminal', 'port_cd', 'Port', 'UN/LOCODE', 'Refers to port', 'Do not add'),
  ('terminal', 'time_zone_cd', 'Time zone whose midnight closes a day', 'code', 'Refers to time_zone', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('calendar_day', 'calendar_dt', 'Calendar date', 'date', 'Generated', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('market_spec', 'spec_cd', 'Market the vehicle was built for', 'code', 'Refers to market_spec. As received: spec_cd', 'Do not add'),
  ('market_spec', 'spec_name', 'Name of the market', 'text', 'Typed in', 'Do not add'),
  ('market_spec', 'vin_check_digit_flag', '1 = VINs for this market carry a check digit in position 9, and the database tests it', '0 or 1', 'US rule; EU-built units carry Z there', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('order_type', 'order_type_cd', 'Order type', 'code', 'Refers to order_type. As received: order_type', 'Do not add'),
  ('order_type', 'order_type_name', 'Name of the order type', 'text', 'Yard schema notes', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('size_class', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('size_class', 'size_class_name', 'Name of the size class', 'text', 'Set from the code', 'Do not add'),
  ('size_class', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('model', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('model', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('model', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('model', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('voyage', 'voyage_no', 'Voyage', 'text', 'Refers to voyage. As received: voyage_no', 'Do not add'),
  ('voyage', 'vessel_name', 'Vessel name. The IMO number is not in the extract', 'text', 'As received: vessel_name', 'Do not add'),
  ('voyage', 'pol_cd', 'Port of loading', 'UN/LOCODE', 'Refers to port. As received: pol_cd', 'Do not add'),
  ('voyage', 'pod_cd', 'Port of discharge', 'UN/LOCODE', 'Refers to port. As received: pod_cd', 'Do not add'),
  ('voyage', 'arrival_dt', 'Vessel arrival date', 'local date', 'As received: arrival_dt', 'Do not add'),
  ('voyage', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('unit', 'vin', 'Vehicle identification number', 'VIN', 'Key. Length, characters, customer prefix and US check digit are tested. As received: vin', 'Count rows; do not add'),
  ('unit', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('unit', 'voyage_no', 'Voyage', 'text', 'Refers to voyage. As received: voyage_no', 'Do not add'),
  ('unit', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('unit', 'model_year_no', 'Model year', 'year', 'As received: model_yr', 'Do not add'),
  ('unit', 'spec_cd', 'Market the vehicle was built for', 'code', 'Refers to market_spec. As received: spec_cd', 'Do not add'),
  ('unit', 'order_type_cd', 'Order type', 'code', 'Refers to order_type. As received: order_type', 'Do not add'),
  ('unit', 'color_name', 'Color', 'text', 'As received: color', 'Do not add'),
  ('unit', 'dealer_name', 'Destination dealer', 'text', 'As received: dest_dealer', 'Do not add'),
  ('unit', 'bl_no', 'Bill of lading', 'text', 'As received: bl_no', 'Do not add'),
  ('unit', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('event_code', 'event_cd', 'Kind of event', 'code', 'Refers to event_code. As received: event_cd', 'Do not add'),
  ('event_code', 'event_name', 'What the event is', 'text', 'yard.event_code', 'Do not add'),
  ('event_code', 'gate_effect_qty', '1 = puts the unit on the terminal, -1 = takes it off, 0 = neither', '-1, 0 or 1', 'From the event definition', 'Do not add'),
  ('event_code', 'cancels_flag', '1 = cancels the event it refers to', '0 or 1', 'From the event definition', 'Do not add'),
  ('event_code', 'corrects_vin_flag', '1 = corrects the VIN on the event it refers to', '0 or 1', 'From the event definition', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('yard_event', 'event_id', 'Event', 'number', 'As received: event_id', 'Count rows; do not add'),
  ('yard_event', 'scanned_vin', 'VIN as scanned or keyed, right or wrong. Not a reference to unit, because a misread VIN is a real record', 'VIN', 'As received: vin', 'Do not add'),
  ('yard_event', 'event_cd', 'Kind of event', 'code', 'Refers to event_code. As received: event_cd', 'Do not add'),
  ('yard_event', 'event_ts', 'When it happened', 'UTC timestamp', 'As received: event_ts', 'Do not add'),
  ('yard_event', 'recorded_ts', 'When the row reached the source database', 'UTC timestamp', 'As received: recorded_ts', 'Do not add'),
  ('yard_event', 'ref_event_id', 'Event this row cancels or corrects', 'number', 'As received: ref_event_id', 'Do not add'),
  ('yard_event', 'corrected_vin', 'Right VIN for the event referred to', 'VIN', 'As received: new_vin', 'Do not add'),
  ('yard_event', 'voyage_no', 'Voyage', 'text', 'Refers to voyage. As received: voyage_no', 'Do not add'),
  ('yard_event', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('yard_event', 'bay_no', 'Bay or station', 'text', 'As received: location_cd', 'Do not add'),
  ('yard_event', 'device_no', 'Scanner or gate', 'text', 'As received: device_id', 'Do not add'),
  ('yard_event', 'cust_cd', 'Customer looked up by the yard system when the row was written. Blank = the scanned VIN was on no manifest', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('yard_event', 'remark_text', 'Remark', 'text', 'As received: remarks', 'Do not add'),
  ('yard_event', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('party', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('party', 'party_name', 'Name of the party', 'text', 'Agreement 1.9', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('hold_code', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('hold_code', 'hold_name', 'Reason for the hold', 'text', 'yard.hold_code', 'Do not add'),
  ('hold_code', 'default_party_cd', 'Party a new hold is recorded against until determined', 'code', 'Refers to party. yard.hold_code', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('hold', 'hold_id', 'Hold', 'number', 'As received: hold_id', 'Count rows; do not add'),
  ('hold', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('hold', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('hold', 'created_ts', 'When the hold was entered', 'UTC timestamp', 'As received: created_ts', 'Do not add'),
  ('hold', 'remark_text', 'Remark', 'text', 'As received: remarks', 'Do not add'),
  ('hold', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('hold_version', 'hold_id', 'Hold', 'number', 'As received: hold_id', 'Count rows; do not add'),
  ('hold_version', 'recorded_ts', 'When this state was recorded. It held until the next row for the hold', 'UTC timestamp', 'created_ts, last_updated_ts or changed_ts', 'Do not add'),
  ('hold_version', 'party_cd', 'Responsible party in this state', 'code', 'Refers to party. As received: resp_party', 'Do not add'),
  ('hold_version', 'placed_ts', 'When the hold began', 'UTC timestamp', 'As received: placed_ts', 'Do not add'),
  ('hold_version', 'released_ts', 'When the hold ended. Blank = open', 'UTC timestamp', 'As received: released_ts', 'Do not add'),
  ('hold_version', 'deleted_flag', '1 = the hold was deleted at source at recorded_ts', '0 or 1', 'hold_audit op = D', 'Do not add'),
  ('hold_version', 'inferred_flag', '1 = state worked out from the hold row because changes were not logged before 18 May 2026', '0 or 1', 'load_extract.py', 'Do not add'),
  ('hold_version', 'audit_id', 'Change log entry that produced this state. Blank for the first state', 'number', 'As received: audit_id', 'Do not add'),
  ('hold_version', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('storage_rate', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('storage_rate', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('storage_rate', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('storage_rate', 'from_day_no', 'First chargeable day number in the tier', 'day number', 'As received: from_day', 'Do not add'),
  ('storage_rate', 'to_day_no', 'Last chargeable day number in the tier. Blank = no upper limit', 'day number', 'As received: to_day', 'Do not add'),
  ('storage_rate', 'rate_cent_amt', 'Rate per chargeable day', 'US cents', 'As received: rate_usd x 100', 'Do not add'),
  ('storage_rate', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('storage_rate', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('storage_rate', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add'),
  ('storage_rate', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('free_time', 'free_id', 'Free time row', 'number', 'As received: free_id', 'Do not add'),
  ('free_time', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('free_time', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('free_time', 'free_day_qty', 'Free storage days for the receipt', 'days', 'As received: free_days', 'Do not add'),
  ('free_time', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('free_time', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('free_time', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add'),
  ('free_time', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('model_class', 'map_id', 'Model class row', 'number', 'Refers to model_class. As received: map_id', 'Do not add'),
  ('model_class', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('model_class', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('model_class', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('model_class', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('model_class', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('model_class', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add'),
  ('model_class', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('excluded_party', 'excluded_party_id', 'Row number', 'number', 'Typed in', 'Do not add'),
  ('excluded_party', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('excluded_party', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('excluded_party', 'excluded_flag', '1 = this party''s open hold makes the day an Excluded Day', '0 or 1', 'Agreement 6.4', 'Do not add'),
  ('excluded_party', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('excluded_party', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('excluded_party', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('reentry_window', 'reentry_window_id', 'Row number', 'number', 'Typed in', 'Do not add'),
  ('reentry_window', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('reentry_window', 'reentry_hour_qty', 'Hours after release within which a return continues the receipt', 'hours', 'Agreement 6.2', 'Do not add'),
  ('reentry_window', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('reentry_window', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('reentry_window', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('charge_type', 'charge_type_cd', 'Kind of charge', 'code', 'Refers to charge_type', 'Do not add'),
  ('charge_type', 'charge_type_name', 'Name of the charge', 'text', 'Invoice register', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('invoice_line', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('invoice_line', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('invoice_line', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('invoice_line', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('invoice_line', 'size_class_cd', 'Size class as printed', 'code', 'Refers to size_class. As received: size_class', 'Do not add'),
  ('invoice_line', 'receipt_dt', 'Receipt date as printed on the invoice. The billing run took it from the UTC clock, so it can be a day late', 'date', 'As received: receipt_dt', 'Do not add'),
  ('invoice_line', 'chargeable_day_qty', 'Chargeable days as printed', 'days', 'As received: chargeable_days. Tested against the tiers', 'Adds up'),
  ('invoice_line', 'line_cent_amt', 'Amount of the line', 'US cents', 'As received: amount_usd x 100', 'Adds up'),
  ('invoice_line', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('invoice_line_tier', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('invoice_line_tier', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('invoice_line_tier', 'tier_no', 'Rate tier as printed', 'number', 'As received: tierN_days', 'Do not add'),
  ('invoice_line_tier', 'day_qty', 'Days in the tier', 'days', 'As received: tierN_days', 'Adds up'),
  ('invoice_line_tier', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('invoice', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('invoice', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('invoice', 'charge_type_cd', 'Kind of charge', 'code', 'Refers to charge_type', 'Do not add'),
  ('invoice', 'billing_month_dt', 'First day of the month invoiced', 'local date', 'As received: period', 'Do not add'),
  ('invoice', 'cut_off_ts', 'Moment at which the billing run read the records', 'UTC timestamp', 'As received: record cut-off (ET), converted', 'Do not add'),
  ('invoice', 'issued_dt', 'Date issued', 'local date', 'As received: issued', 'Do not add'),
  ('invoice', 'line_qty', 'Number of lines', 'lines', 'As received: lines. The database tests it against the lines', 'Adds up'),
  ('invoice', 'total_cent_amt', 'Invoice total', 'US cents', 'As received: total_usd x 100. The database tests it against the lines', 'Adds up'),
  ('invoice', 'run_time_zone_cd', 'Clock on which the billing run closed its days', 'code', 'Refers to time_zone. Set by load_extract.py --run-clock', 'Do not add'),
  ('invoice', 'note_text', 'Note', 'text', 'As received: note', 'Do not add'),
  ('invoice', 'load_batch_id', 'Extract that brought the row. Blank on a row typed in by hand', 'number', 'Set by load_extract.py', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('memo', 'memo_no', 'Memo', 'text', 'From the memo', 'Do not add'),
  ('memo', 'invoice_no', 'Invoice the memo refers to', 'text', 'Refers to invoice', 'Do not add'),
  ('memo', 'issued_dt', 'Date of the memo', 'local date', 'From the memo', 'Do not add'),
  ('memo', 'memo_cent_amt', 'Amount of the memo: negative = credit to the customer, positive = debit', 'US cents', 'From the memo', 'Adds up'),
  ('memo', 'note_text', 'Note', 'text', 'From the memo', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('as_of_point', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('as_of_point', 'as_of_name', 'Description of the moment', 'text', 'Typed in, or set by v_calc_as_of', 'Do not add'),
  ('as_of_point', 'record_ts', 'The moment itself', 'UTC timestamp', 'Typed in, or converted from local time', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('difference_cause', 'cause_cd', 'Cause', 'code', 'Refers to difference_cause', 'Do not add'),
  ('difference_cause', 'step_no', 'Order in which the cause is separated', 'number', 'difference_cause', 'Do not add'),
  ('difference_cause', 'cause_name', 'Name of the cause', 'text', 'difference_cause', 'Do not add'),
  ('difference_cause', 'cause_text', 'What the cause means', 'text', 'Typed in', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('md_object', 'object_name', 'Table or view', 'text', 'Refers to md_object', 'Do not add'),
  ('md_object', 'object_type_text', 'table or view', 'text', '04_metadata.sql', 'Do not add'),
  ('md_object', 'purpose_text', 'What it is for', 'text', '04_metadata.sql', 'Do not add'),
  ('md_object', 'grain_text', 'What one row stands for', 'text', '04_metadata.sql', 'Do not add'),
  ('md_object', 'source_text', 'Where the rows come from', 'text', '04_metadata.sql', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('md_column', 'object_name', 'Table or view', 'text', 'Refers to md_object', 'Do not add'),
  ('md_column', 'column_name', 'Column', 'text', '04_metadata.sql', 'Do not add'),
  ('md_column', 'definition_text', 'What the column holds', 'text', '04_metadata.sql', 'Do not add'),
  ('md_column', 'unit_text', 'Unit or kind of value', 'text', '04_metadata.sql', 'Do not add'),
  ('md_column', 'rule_text', 'Where the value comes from or how it is worked out', 'text', '04_metadata.sql', 'Do not add'),
  ('md_column', 'additivity_text', 'Whether and how it may be added up', 'text', '04_metadata.sql', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_as_of', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_as_of', 'as_of_name', 'Description of the moment', 'text', 'Typed in, or set by v_calc_as_of', 'Do not add'),
  ('v_calc_as_of', 'basis_text', 'CURRENT, POINT, INVOICE or STEP', 'text', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'event_known_ts', 'Yard events recorded by this moment count', 'UTC timestamp', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'hold_known_ts', 'Hold states recorded by this moment count', 'UTC timestamp', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'terms_known_ts', 'Terms entered by this moment count', 'UTC timestamp', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'horizon_ts', 'Days are counted up to the last one closed before this moment', 'UTC timestamp', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'close_time_zone_cd', 'Clock used to close days when it is not the terminal''s own', 'code', 'Refers to time_zone. Set only on step 1', 'Do not add'),
  ('v_calc_as_of', 'first_dt', 'First day reported', 'local date', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'before_dt', 'Days before this date are reported', 'local date', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'gate_before_dt', 'Gate events on or after this date are not needed', 'UTC date', 'Set by the view', 'Do not add'),
  ('v_calc_as_of', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_cancelled_event', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_cancelled_event', 'cancelled_event_id', 'Event that does not count', 'number', 'Target of a VOID that itself counts', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_vin_correction', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_vin_correction', 'ref_event_id', 'Event this row cancels or corrects', 'number', 'As received: ref_event_id', 'Do not add'),
  ('v_calc_vin_correction', 'correcting_event_id', 'Event that supplied the right VIN. Blank = VIN was right', 'number', 'Newest VINC that counts', 'Do not add'),
  ('v_calc_vin_correction', 'corrected_vin', 'Right VIN for the event referred to', 'VIN', 'As received: new_vin', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_gate_event', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_gate_event', 'vin', 'VIN after any correction', 'VIN', 'corrected_vin if a correction counts, else scanned_vin', 'Count rows; do not add'),
  ('v_calc_gate_event', 'event_id', 'Event', 'number', 'As received: event_id', 'Count rows; do not add'),
  ('v_calc_gate_event', 'correcting_event_id', 'Event that supplied the right VIN. Blank = VIN was right', 'number', 'Newest VINC that counts', 'Do not add'),
  ('v_calc_gate_event', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_calc_gate_event', 'event_ts', 'When it happened', 'UTC timestamp', 'As received: event_ts', 'Do not add'),
  ('v_calc_gate_event', 'gate_effect_qty', '1 = puts the unit on the terminal, -1 = takes it off, 0 = neither', '-1, 0 or 1', 'From the event definition', 'Do not add'),
  ('v_calc_gate_event', 'event_dt', 'Date of the event', 'local date', 'event_ts plus the terminal offset', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_stay', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_stay', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_stay', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_calc_stay', 'first_dt', 'First day reported', 'local date', 'Set by the view', 'Do not add'),
  ('v_calc_stay', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_stay', 'stay_no', 'Which stay of the unit this is, 1 = first', 'number', 'Arrival order', 'Do not add'),
  ('v_calc_stay', 'new_receipt_flag', '1 = this stay opened a receipt', '0 or 1', 'Agreement 6.2', 'Do not add'),
  ('v_calc_stay', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_stay', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_stay', 'in_ts', 'Arrival', 'UTC timestamp', 'event_ts of in_event_id', 'Do not add'),
  ('v_calc_stay', 'in_dt', 'Arrival date', 'local date', 'in_ts plus the terminal offset', 'Do not add'),
  ('v_calc_stay', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_stay', 'out_ts', 'Departure. Blank = still there', 'UTC timestamp', 'event_ts of out_event_id', 'Do not add'),
  ('v_calc_stay', 'out_dt', 'Departure date. Not a storage day', 'local date', 'out_ts plus the terminal offset', 'Do not add'),
  ('v_calc_stay', 'last_out_dt', 'Departure date of the unit''s last stay, 9999-12-31 if still there', 'local date', 'Maximum over the unit', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_model_class', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_model_class', 'map_id', 'Model class row', 'number', 'Refers to model_class. As received: map_id', 'Do not add'),
  ('v_calc_model_class', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_model_class', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_calc_model_class', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_calc_model_class', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('v_calc_model_class', 'effective_to_dt', 'Last day the row applies; 9999-12-31 = still open', 'local date', 'Day before the next set for the same key begins', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_free_time', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_free_time', 'free_id', 'Free time row', 'number', 'As received: free_id', 'Do not add'),
  ('v_calc_free_time', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_free_time', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_calc_free_time', 'free_day_qty', 'Free storage days for the receipt', 'days', 'As received: free_days', 'Do not add'),
  ('v_calc_free_time', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('v_calc_free_time', 'effective_to_dt', 'Last day the row applies; 9999-12-31 = still open', 'local date', 'Day before the next set for the same key begins', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_storage_rate', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_storage_rate', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_calc_storage_rate', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_storage_rate', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_calc_storage_rate', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('v_calc_storage_rate', 'effective_to_dt', 'Last day the row applies; 9999-12-31 = still open', 'local date', 'Day before the next set for the same key begins', 'Do not add'),
  ('v_calc_storage_rate', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_calc_storage_rate', 'from_day_no', 'First chargeable day number in the tier', 'day number', 'As received: from_day', 'Do not add'),
  ('v_calc_storage_rate', 'to_day_no', 'Last chargeable day number in the tier; 999999 = no upper limit', 'day number', 'storage_rate.to_day_no', 'Do not add'),
  ('v_calc_storage_rate', 'rate_cent_amt', 'Rate per chargeable day', 'US cents', 'As received: rate_usd x 100', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_excluded_party', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_excluded_party', 'excluded_party_id', 'Row number', 'number', 'Typed in', 'Do not add'),
  ('v_calc_excluded_party', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_excluded_party', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('v_calc_excluded_party', 'excluded_flag', '1 = this party''s open hold makes the day an Excluded Day', '0 or 1', 'Agreement 6.4', 'Do not add'),
  ('v_calc_excluded_party', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('v_calc_excluded_party', 'effective_to_dt', 'Last day the row applies; 9999-12-31 = still open', 'local date', 'Day before the next set for the same key begins', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_hold', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_hold', 'hold_id', 'Hold', 'number', 'As received: hold_id', 'Count rows; do not add'),
  ('v_calc_hold', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_hold', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_hold', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('v_calc_hold', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('v_calc_hold', 'placed_ts', 'When the hold began', 'UTC timestamp', 'As received: placed_ts', 'Do not add'),
  ('v_calc_hold', 'released_ts', 'When the hold ended. Blank = open', 'UTC timestamp', 'As received: released_ts', 'Do not add'),
  ('v_calc_hold', 'inferred_flag', '1 = state worked out from the hold row because changes were not logged before 18 May 2026', '0 or 1', 'load_extract.py', 'Do not add'),
  ('v_calc_hold', 'placed_dt', 'Date the hold began', 'local date', 'placed_ts plus the terminal offset', 'Do not add'),
  ('v_calc_hold', 'released_dt', 'Date the hold ended. That day does not count as held', 'local date', 'released_ts plus the terminal offset', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_receipt', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_receipt', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_receipt', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_receipt', 'receipt_ts', 'Start of the receipt', 'UTC timestamp', 'Arrival of its first stay', 'Do not add'),
  ('v_calc_receipt', 'receipt_dt', 'Date of receipt', 'local date', 'receipt_ts plus the terminal offset', 'Do not add'),
  ('v_calc_receipt', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_receipt', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_calc_receipt', 'receipt_size_class_cd', 'Size class on the date of receipt, which fixes free time', 'code', 'Refers to size_class. Agreement 6.3', 'Do not add'),
  ('v_calc_receipt', 'free_day_qty', 'Free days fixed at receipt. Blank = no terms in effect', 'days', 'Agreement 6.3', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_spell', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_spell', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_spell', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_spell', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_calc_spell', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_spell', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_spell', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_spell', 'in_dt', 'Arrival date', 'local date', 'in_ts plus the terminal offset', 'Do not add'),
  ('v_calc_spell', 'first_dt', 'First day reported', 'local date', 'Set by the view', 'Do not add'),
  ('v_calc_spell', 'end_dt', 'First date not counted', 'local date', 'Departure, the moment itself, or the end of the month reported', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_day', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_day', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_day', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_day', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_calc_day', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_day', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_day', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_day', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_calc_day', 'first_dt', 'First day reported', 'local date', 'Set by the view', 'Do not add'),
  ('v_calc_day', 'cust_cd', 'Customer', 'code', 'Refers to customer. As received: cust_cd', 'Do not add'),
  ('v_calc_day', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_calc_day', 'free_day_qty', 'Free storage days for the receipt', 'days', 'As received: free_days', 'Do not add'),
  ('v_calc_day', 'excluded_flag', '1 = Excluded Day', '0 or 1', 'A hold of an excluding party was open at the close of the day', 'Do not add'),
  ('v_calc_day', 'after_free_day_no', 'Days used after free time ran out; 0 = still free', 'day number', 'Running count of days not excluded, less free_day_qty', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_charge', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_charge', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_charge', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_charge', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_calc_charge', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_calc_charge', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_calc_charge', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_charge', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_charge', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_calc_charge', 'day_kind_text', 'EXCLUDED, FREE or CHARGEABLE', 'text', 'Agreement 6.3 to 6.5', 'Do not add'),
  ('v_calc_charge', 'chargeable_day_no', 'Number of the chargeable day within the receipt', 'day number', 'Agreement 6.5; runs on across months', 'Do not add'),
  ('v_calc_charge', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_calc_charge', 'map_id', 'Model class row', 'number', 'Refers to model_class. As received: map_id', 'Do not add'),
  ('v_calc_charge', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_calc_charge', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_calc_charge', 'charge_cent_amt', 'Storage charge', 'US cents', 'Rate row in effect that day for the day number (agreement 6.6)', 'Adds up within one as_of_cd');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_month', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_calc_month', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_month', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_month', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_calc_month', 'month_dt', 'First day of the month', 'local date', 'From storage_dt', 'Do not add'),
  ('v_calc_month', 'storage_day_qty', 'Storage days', 'unit-days', 'Count of storage days', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'excluded_day_qty', 'Excluded Days: not charged and use no free time', 'unit-days', 'Agreement 6.4', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'free_day_used_qty', 'Free days used', 'unit-days', 'Agreement 6.3', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up within one as_of_cd'),
  ('v_calc_month', 'charge_cent_amt', 'Storage charge', 'US cents', 'Rate row in effect that day for the day number (agreement 6.6)', 'Adds up within one as_of_cd');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_late_record', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_calc_late_record', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_late_record', 'cause_cd', 'Cause', 'code', 'Refers to difference_cause', 'Do not add'),
  ('v_calc_late_record', 'change_text', 'What changed', 'text', 'From the late record', 'Do not add'),
  ('v_calc_late_record', 'record_text', 'Source record that changed, with the date it was recorded (UTC)', 'text', 'From the late record', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_late_terms', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_calc_late_terms', 'change_text', 'What changed', 'text', 'From the late record', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_step', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_calc_step', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_step', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_step', 'step_no', 'Step: 0 invoice, 1 to 5 as in difference_cause', 'number', 'difference_cause', 'Do not add'),
  ('v_calc_step', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('v_calc_step', 'step_cent_amt', 'Charge at the step; step 0 is the invoice', 'US cents', 'See difference_cause', 'Adds up within one step');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_difference', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_calc_difference', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_difference', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_calc_difference', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('v_calc_difference', 'step_0_cent_amt', 'Amount invoiced', 'US cents', 'v_calc_step', 'Adds up'),
  ('v_calc_difference', 'step_1_cent_amt', 'Charge at step 1 of difference_cause', 'US cents', 'v_calc_step', 'Adds up'),
  ('v_calc_difference', 'step_2_cent_amt', 'Charge at step 2 of difference_cause', 'US cents', 'v_calc_step', 'Adds up'),
  ('v_calc_difference', 'step_3_cent_amt', 'Charge at step 3 of difference_cause', 'US cents', 'v_calc_step', 'Adds up'),
  ('v_calc_difference', 'step_4_cent_amt', 'Charge at step 4 of difference_cause', 'US cents', 'v_calc_step', 'Adds up'),
  ('v_calc_difference', 'step_5_cent_amt', 'Charge at step 5 of difference_cause', 'US cents', 'v_calc_step', 'Adds up');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_calc_late_list', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_calc_late_list', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_calc_late_list', 'cause_cd', 'Cause', 'code', 'Refers to difference_cause', 'Do not add'),
  ('v_calc_late_list', 'change_text', 'What changed', 'text', 'From the late record', 'Do not add'),
  ('v_calc_late_list', 'record_text', 'Source record that changed, with the date it was recorded (UTC)', 'text', 'From the late record', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_unit', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_unit', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_unit', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_unit', 'model_year_no', 'Model year', 'year', 'As received: model_yr', 'Do not add'),
  ('v_unit', 'spec_cd', 'Market the vehicle was built for', 'code', 'Refers to market_spec. As received: spec_cd', 'Do not add'),
  ('v_unit', 'spec_name', 'Name of the market', 'text', 'Typed in', 'Do not add'),
  ('v_unit', 'order_type_cd', 'Order type', 'code', 'Refers to order_type. As received: order_type', 'Do not add'),
  ('v_unit', 'order_type_name', 'Name of the order type', 'text', 'Yard schema notes', 'Do not add'),
  ('v_unit', 'color_name', 'Color', 'text', 'As received: color', 'Do not add'),
  ('v_unit', 'dealer_name', 'Destination dealer', 'text', 'As received: dest_dealer', 'Do not add'),
  ('v_unit', 'voyage_no', 'Voyage', 'text', 'Refers to voyage. As received: voyage_no', 'Do not add'),
  ('v_unit', 'vessel_name', 'Vessel name. The IMO number is not in the extract', 'text', 'As received: vessel_name', 'Do not add'),
  ('v_unit', 'pol_cd', 'Port of loading', 'UN/LOCODE', 'Refers to port. As received: pol_cd', 'Do not add'),
  ('v_unit', 'pod_cd', 'Port of discharge', 'UN/LOCODE', 'Refers to port. As received: pod_cd', 'Do not add'),
  ('v_unit', 'arrival_dt', 'Vessel arrival date', 'local date', 'As received: arrival_dt', 'Do not add'),
  ('v_unit', 'bl_no', 'Bill of lading', 'text', 'As received: bl_no', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_yard_event', 'event_id', 'Event', 'number', 'As received: event_id', 'Count rows; do not add'),
  ('v_yard_event', 'vin', 'VIN after any correction', 'VIN', 'corrected_vin if a correction counts, else scanned_vin', 'Count rows; do not add'),
  ('v_yard_event', 'scanned_vin', 'VIN as scanned or keyed, right or wrong. Not a reference to unit, because a misread VIN is a real record', 'VIN', 'As received: vin', 'Do not add'),
  ('v_yard_event', 'event_cd', 'Kind of event', 'code', 'Refers to event_code. As received: event_cd', 'Do not add'),
  ('v_yard_event', 'event_name', 'What the event is', 'text', 'yard.event_code', 'Do not add'),
  ('v_yard_event', 'event_local_ts', 'When it happened', 'local timestamp', 'event_ts plus the terminal offset', 'Do not add'),
  ('v_yard_event', 'event_ts', 'When it happened', 'UTC timestamp', 'As received: event_ts', 'Do not add'),
  ('v_yard_event', 'recorded_ts', 'When the row reached the source database', 'UTC timestamp', 'As received: recorded_ts', 'Do not add'),
  ('v_yard_event', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_yard_event', 'bay_no', 'Bay or station', 'text', 'As received: location_cd', 'Do not add'),
  ('v_yard_event', 'device_no', 'Scanner or gate', 'text', 'As received: device_id', 'Do not add'),
  ('v_yard_event', 'ref_event_id', 'Event this row cancels or corrects', 'number', 'As received: ref_event_id', 'Do not add'),
  ('v_yard_event', 'cancelled_flag', '1 = a later VOID cancelled this event and it does not count', '0 or 1', 'v_calc_cancelled_event', 'Do not add'),
  ('v_yard_event', 'remark_text', 'Remark', 'text', 'As received: remarks', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_hold', 'hold_id', 'Hold', 'number', 'As received: hold_id', 'Count rows; do not add'),
  ('v_hold', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_hold', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('v_hold', 'hold_name', 'Reason for the hold', 'text', 'yard.hold_code', 'Do not add'),
  ('v_hold', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('v_hold', 'party_name', 'Name of the party', 'text', 'Agreement 1.9', 'Do not add'),
  ('v_hold', 'placed_ts', 'When the hold began', 'UTC timestamp', 'As received: placed_ts', 'Do not add'),
  ('v_hold', 'released_ts', 'When the hold ended. Blank = open', 'UTC timestamp', 'As received: released_ts', 'Do not add'),
  ('v_hold', 'placed_dt', 'Date the hold began', 'local date', 'placed_ts plus the terminal offset', 'Do not add'),
  ('v_hold', 'released_dt', 'Date the hold ended. That day does not count as held', 'local date', 'released_ts plus the terminal offset', 'Do not add'),
  ('v_hold', 'remark_text', 'Remark', 'text', 'As received: remarks', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_rate', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_storage_rate', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_storage_rate', 'effective_from_dt', 'First day the row applies', 'local date', 'As received: eff_from_dt', 'Do not add'),
  ('v_storage_rate', 'effective_to_dt', 'Last day the row applies; 9999-12-31 = still open', 'local date', 'Day before the next set for the same key begins', 'Do not add'),
  ('v_storage_rate', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_storage_rate', 'from_day_no', 'First chargeable day number in the tier', 'day number', 'As received: from_day', 'Do not add'),
  ('v_storage_rate', 'to_day_no', 'Last chargeable day number in the tier. Blank = no upper limit', 'day number', 'As received: to_day', 'Do not add'),
  ('v_storage_rate', 'rate_amt', 'Rate per chargeable day', 'US dollars', 'rate_cent_amt / 100', 'Do not add'),
  ('v_storage_rate', 'entered_ts', 'When the row was entered at source, which is when it became known', 'UTC timestamp', 'As received: entered_ts', 'Do not add'),
  ('v_storage_rate', 'source_ref_text', 'Agreement document and section', 'text', 'As received: source_ref', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_stay', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_stay', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_stay', 'stay_no', 'Which stay of the unit this is, 1 = first', 'number', 'Arrival order', 'Do not add'),
  ('v_stay', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_stay', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_stay', 'in_local_ts', 'Arrival', 'local timestamp', 'in_ts plus the terminal offset', 'Do not add'),
  ('v_stay', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_stay', 'out_local_ts', 'Departure. Blank = still there', 'local timestamp', 'out_ts plus the terminal offset', 'Do not add'),
  ('v_stay', 'in_ts', 'Arrival', 'UTC timestamp', 'event_ts of in_event_id', 'Do not add'),
  ('v_stay', 'out_ts', 'Departure. Blank = still there', 'UTC timestamp', 'event_ts of out_event_id', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_unit_status', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_unit_status', 'position_ts', 'The moment itself, or the newest extract for CURRENT', 'UTC timestamp', 'v_calc_as_of', 'Do not add'),
  ('v_unit_status', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_unit_status', 'position_text', 'ON TERMINAL, RELEASED or NOT RECEIVED', 'text', 'v_stay at position_ts', 'Do not add'),
  ('v_unit_status', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_unit_status', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_unit_status', 'open_hold_qty', 'Holds open at that moment', 'holds', 'v_hold at position_ts', 'Adds up within one as_of_cd'),
  ('v_unit_status', 'hold_list_text', 'Open holds as code (party)', 'text', 'v_hold at position_ts', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_terminal_count', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_terminal_count', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_terminal_count', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_terminal_count', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_terminal_count', 'unit_qty', 'Units', 'units', 'Count', 'Adds up over models, not over days or months');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_day_as_of', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_storage_day_as_of', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_storage_day_as_of', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_storage_day_as_of', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_storage_day_as_of', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_day_as_of', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_storage_day_as_of', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_storage_day_as_of', 'day_kind_text', 'EXCLUDED, FREE or CHARGEABLE', 'text', 'Agreement 6.3 to 6.5', 'Do not add'),
  ('v_storage_day_as_of', 'chargeable_day_no', 'Number of the chargeable day within the receipt', 'day number', 'Agreement 6.5; runs on across months', 'Do not add'),
  ('v_storage_day_as_of', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_storage_day_as_of', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_storage_day_as_of', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_storage_day_as_of', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up within one as_of_cd'),
  ('v_storage_day_as_of', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day_as_of', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day_as_of', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day_as_of', 'map_id', 'Model class row', 'number', 'Refers to model_class. As received: map_id', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_day', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_storage_day', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_storage_day', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_storage_day', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_day', 'terminal_cd', 'Terminal', 'code', 'Refers to terminal. As received: terminal_cd', 'Do not add'),
  ('v_storage_day', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_storage_day', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_storage_day', 'day_kind_text', 'EXCLUDED, FREE or CHARGEABLE', 'text', 'Agreement 6.3 to 6.5', 'Do not add'),
  ('v_storage_day', 'chargeable_day_no', 'Number of the chargeable day within the receipt', 'day number', 'Agreement 6.5; runs on across months', 'Do not add'),
  ('v_storage_day', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_storage_day', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_storage_day', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_storage_day', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up; round the sum to 2 decimals'),
  ('v_storage_day', 'rate_source_text', 'Agreement document behind the rate', 'text', 'storage_rate.source_ref_text', 'Do not add'),
  ('v_storage_day', 'in_event_id', 'Yard event that put the unit on the terminal', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day', 'in_correcting_event_id', 'Yard event that corrected the VIN on the arrival, if any', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day', 'out_event_id', 'Yard event that took the unit off the terminal. Blank = still there', 'number', 'Refers to yard_event', 'Do not add'),
  ('v_storage_day', 'map_id', 'Model class row', 'number', 'Refers to model_class. As received: map_id', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_month_as_of', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_storage_month_as_of', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_month_as_of', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_storage_month_as_of', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_storage_month_as_of', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_storage_month_as_of', 'storage_day_qty', 'Storage days', 'unit-days', 'Count of storage days', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'excluded_day_qty', 'Excluded Days: not charged and use no free time', 'unit-days', 'Agreement 6.4', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'free_day_used_qty', 'Free days used', 'unit-days', 'Agreement 6.3', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up within one as_of_cd'),
  ('v_storage_month_as_of', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up within one as_of_cd');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_month', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_month', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_storage_month', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_storage_month', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_storage_month', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_storage_month', 'storage_day_qty', 'Storage days', 'unit-days', 'Count of storage days', 'Adds up'),
  ('v_storage_month', 'excluded_day_qty', 'Excluded Days: not charged and use no free time', 'unit-days', 'Agreement 6.4', 'Adds up'),
  ('v_storage_month', 'free_day_used_qty', 'Free days used', 'unit-days', 'Agreement 6.3', 'Adds up'),
  ('v_storage_month', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up'),
  ('v_storage_month', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up'),
  ('v_storage_month', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up'),
  ('v_storage_month', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up'),
  ('v_storage_month', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up'),
  ('v_storage_month', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up; round the sum to 2 decimals');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_month_tier', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_month_tier', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_storage_month_tier', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_storage_month_tier', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_storage_month_tier', 'tier_no', 'Rate tier, 1 for the lowest day numbers', 'number', 'Order of from_day_no within the rate set', 'Do not add'),
  ('v_storage_month_tier', 'rate_id', 'Rate row', 'number', 'Refers to storage_rate. As received: rate_id', 'Do not add'),
  ('v_storage_month_tier', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up'),
  ('v_storage_month_tier', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up; round the sum to 2 decimals');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_unit_month', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_unit_month', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_unit_month', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_unit_month', 'receipt_qty', 'Receipts', 'receipts', 'Count', 'Do not add over months: a receipt can span several'),
  ('v_unit_month', 'storage_day_qty', 'Storage days', 'unit-days', 'Count of storage days', 'Adds up'),
  ('v_unit_month', 'excluded_day_qty', 'Excluded Days: not charged and use no free time', 'unit-days', 'Agreement 6.4', 'Adds up'),
  ('v_unit_month', 'free_day_used_qty', 'Free days used', 'unit-days', 'Agreement 6.3', 'Adds up'),
  ('v_unit_month', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up'),
  ('v_unit_month', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up'),
  ('v_unit_month', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up'),
  ('v_unit_month', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up'),
  ('v_unit_month', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up'),
  ('v_unit_month', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up; round the sum to 2 decimals');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_storage_total', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_storage_total', 'unit_qty', 'Units with a storage day in the month', 'units', 'Distinct units', 'Do not add over months'),
  ('v_storage_total', 'receipt_qty', 'Receipts', 'receipts', 'Count', 'Do not add over months: a receipt can span several'),
  ('v_storage_total', 'storage_day_qty', 'Storage days', 'unit-days', 'Count of storage days', 'Adds up'),
  ('v_storage_total', 'excluded_day_qty', 'Excluded Days: not charged and use no free time', 'unit-days', 'Agreement 6.4', 'Adds up'),
  ('v_storage_total', 'free_day_used_qty', 'Free days used', 'unit-days', 'Agreement 6.3', 'Adds up'),
  ('v_storage_total', 'chargeable_day_qty', 'Chargeable days', 'days', 'Days marked CHARGEABLE', 'Adds up'),
  ('v_storage_total', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up'),
  ('v_storage_total', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up'),
  ('v_storage_total', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up'),
  ('v_storage_total', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up'),
  ('v_storage_total', 'charge_amt', 'Storage charge', 'US dollars', 'Cents / 100', 'Adds up; round the sum to 2 decimals');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_invoice_line', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_invoice_line', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_invoice_line', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('v_invoice_line', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_invoice_line', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_invoice_line', 'size_class_cd', 'Size class', 'code', 'Refers to size_class', 'Do not add'),
  ('v_invoice_line', 'receipt_dt', 'Receipt date as printed on the invoice. The billing run took it from the UTC clock, so it can be a day late', 'date', 'As received: receipt_dt', 'Do not add'),
  ('v_invoice_line', 'tier_1_day_qty', 'Chargeable days in tier 1', 'unit-days', 'tier_no = 1', 'Adds up'),
  ('v_invoice_line', 'tier_2_day_qty', 'Chargeable days in tier 2', 'unit-days', 'tier_no = 2', 'Adds up'),
  ('v_invoice_line', 'tier_3_day_qty', 'Chargeable days in tier 3', 'unit-days', 'tier_no = 3', 'Adds up'),
  ('v_invoice_line', 'tier_4_up_day_qty', 'Chargeable days in tier 4 and above. Zero under today''s schedule', 'unit-days', 'tier_no >= 4', 'Adds up'),
  ('v_invoice_line', 'chargeable_day_qty', 'Chargeable days as printed', 'days', 'invoice_line', 'Adds up'),
  ('v_invoice_line', 'invoiced_amt', 'Amount invoiced', 'US dollars', 'invoice_line or invoice, cents / 100', 'Adds up');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_invoice_check', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_invoice_check', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_invoice_check', 'cut_off_ts', 'Moment at which the billing run read the records', 'UTC timestamp', 'As received: record cut-off (ET), converted', 'Do not add'),
  ('v_invoice_check', 'issued_dt', 'Date issued', 'local date', 'As received: issued', 'Do not add'),
  ('v_invoice_check', 'invoiced_line_qty', 'Lines on the invoice', 'lines', 'invoice.line_qty', 'Adds up'),
  ('v_invoice_check', 'invoiced_amt', 'Amount invoiced', 'US dollars', 'invoice_line or invoice, cents / 100', 'Adds up'),
  ('v_invoice_check', 'cut_off_line_qty', 'Receipts with a charge on the records and terms at the cut-off, days closed in Baltimore time', 'receipts', 'Step 2', 'Adds up'),
  ('v_invoice_check', 'cut_off_charge_amt', 'Charge on the records and terms at the cut-off, days closed in Baltimore time', 'US dollars', 'Step 2', 'Adds up'),
  ('v_invoice_check', 'cut_off_difference_amt', 'cut_off_charge_amt less invoiced_amt', 'US dollars', 'Subtraction', 'Adds up'),
  ('v_invoice_check', 'billing_run_charge_amt', 'Charge on the same records and terms with days closed on the run''s own clock', 'US dollars', 'Step 1', 'Adds up'),
  ('v_invoice_check', 'billing_run_match_line_qty', 'Invoice lines whose amount that calculation reproduces to the cent', 'lines', 'Step 1 = step 0', 'Adds up'),
  ('v_invoice_check', 'hold_history_inferred_flag', '1 = the cut-off is before hold changes were logged, so some hold states are inferred', '0 or 1', 'source_system.hold_log_start_ts', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_difference_cause', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_difference_cause', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_difference_cause', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('v_difference_cause', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_difference_cause', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_difference_cause', 'cause_cd', 'Cause', 'code', 'Refers to difference_cause', 'Do not add'),
  ('v_difference_cause', 'step_no', 'Order in which the cause is separated', 'number', 'difference_cause', 'Do not add'),
  ('v_difference_cause', 'cause_name', 'Name of the cause', 'text', 'difference_cause', 'Do not add'),
  ('v_difference_cause', 'change_text', 'What changed', 'text', 'From the late record', 'Do not add'),
  ('v_difference_cause', 'record_text', 'Source record that changed, with the date it was recorded (UTC)', 'text', 'From the late record', 'Do not add'),
  ('v_difference_cause', 'cause_amt', 'Part of the difference due to this cause: negative = the charge is now lower', 'US dollars', 'Change in the charge from one step to the next', 'Adds up');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_charge_difference', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_charge_difference', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_charge_difference', 'line_no', 'Invoice line. Blank = no line was issued', 'number', 'As received: line_no', 'Do not add'),
  ('v_charge_difference', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_charge_difference', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_charge_difference', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_charge_difference', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_charge_difference', 'invoiced_amt', 'Amount invoiced', 'US dollars', 'invoice_line or invoice, cents / 100', 'Adds up'),
  ('v_charge_difference', 'current_charge_amt', 'Charge on the records and agreement as they are now', 'US dollars', 'Step 5', 'Adds up'),
  ('v_charge_difference', 'difference_amt', 'current_charge_amt less invoiced_amt: negative = credit due to the customer', 'US dollars', 'Subtraction', 'Adds up'),
  ('v_charge_difference', 'run_cause_amt', 'Part due to the billing run not being reproduced', 'US dollars', 'Step 1 less invoice', 'Adds up'),
  ('v_charge_difference', 'day_cause_amt', 'Part due to days closed at midnight UTC', 'US dollars', 'Step 2 less step 1', 'Adds up'),
  ('v_charge_difference', 'yard_cause_amt', 'Part due to yard records corrected after the cut-off', 'US dollars', 'Step 3 less step 2', 'Adds up'),
  ('v_charge_difference', 'hold_cause_amt', 'Part due to hold records corrected after the cut-off', 'US dollars', 'Step 4 less step 3', 'Adds up'),
  ('v_charge_difference', 'terms_cause_amt', 'Part due to terms entered after the cut-off', 'US dollars', 'Step 5 less step 4', 'Adds up'),
  ('v_charge_difference', 'cause_list_text', 'Every cause that moved the line', 'text', 'Causes with a part other than zero', 'Do not add'),
  ('v_charge_difference', 'record_text', 'Source record that changed, with the date it was recorded (UTC)', 'text', 'From the late record', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_difference_summary', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_difference_summary', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_difference_summary', 'cause_cd', 'Cause', 'code', 'Refers to difference_cause', 'Do not add'),
  ('v_difference_summary', 'step_no', 'Order in which the cause is separated', 'number', 'difference_cause', 'Do not add'),
  ('v_difference_summary', 'cause_name', 'Name of the cause', 'text', 'difference_cause', 'Do not add'),
  ('v_difference_summary', 'change_text', 'What changed', 'text', 'From the late record', 'Do not add'),
  ('v_difference_summary', 'line_qty', 'Lines, or receipt-months with no line, touched by the cause', 'lines', 'Count', 'Do not add: a line can have several causes'),
  ('v_difference_summary', 'cause_amt', 'Part of the difference due to this cause: negative = the charge is now lower', 'US dollars', 'Change in the charge from one step to the next', 'Adds up');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_invoice_balance', 'invoice_no', 'Invoice', 'text', 'Refers to invoice. As received: invoice_no', 'Count rows; do not add'),
  ('v_invoice_balance', 'month_no', 'Month of the storage day', 'YYYY-MM', 'From storage_dt, or the invoice month', 'Do not add'),
  ('v_invoice_balance', 'invoiced_amt', 'Amount invoiced', 'US dollars', 'invoice_line or invoice, cents / 100', 'Adds up'),
  ('v_invoice_balance', 'current_charge_amt', 'Charge on the records and agreement as they are now', 'US dollars', 'Step 5', 'Adds up'),
  ('v_invoice_balance', 'difference_amt', 'current_charge_amt less invoiced_amt: negative = credit due to the customer', 'US dollars', 'Subtraction', 'Adds up'),
  ('v_invoice_balance', 'memo_amt', 'Memos issued so far', 'US dollars', 'Sum of memo', 'Adds up'),
  ('v_invoice_balance', 'to_settle_amt', 'Difference not yet covered by a memo: negative = credit due to the customer', 'US dollars', 'difference_amt less memo_amt', 'Adds up');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_hold_day', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_hold_day', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_hold_day', 'storage_dt', 'Storage day: the unit was on the terminal at midnight Baltimore time at the close of this date', 'local date', 'in_dt <= day < out_dt (agreement 1.8)', 'Count rows; do not add'),
  ('v_hold_day', 'hold_id', 'Hold', 'number', 'As received: hold_id', 'Count rows; do not add'),
  ('v_hold_day', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('v_hold_day', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('v_hold_day', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_hold_day', 'day_kind_text', 'EXCLUDED, FREE or CHARGEABLE', 'text', 'Agreement 6.3 to 6.5', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_hold_day_total', 'period_type_text', 'MONTH, QUARTER or YEAR', 'text', 'Set by the view', 'Do not add'),
  ('v_hold_day_total', 'period_no', 'Period: 2026-04, 2026-Q2 or 2026', 'text', 'From the local date', 'Do not add across period types'),
  ('v_hold_day_total', 'breakdown_text', 'What the row is split by', 'text', 'Set by the view', 'Do not add across breakdowns'),
  ('v_hold_day_total', 'hold_cd', 'Hold code', 'code', 'Refers to hold_code. As received: hold_cd', 'Do not add'),
  ('v_hold_day_total', 'party_cd', 'Responsible party', 'code', 'Refers to party', 'Do not add'),
  ('v_hold_day_total', 'unit_qty', 'Units held at least one day', 'units', 'Distinct units', 'Do not add'),
  ('v_hold_day_total', 'hold_day_qty', 'Storage days at whose close at least one such hold was open, each unit-day counted once', 'unit-days', 'Distinct unit and day', 'Adds up over months of one breakdown row. Do not add over hold codes or parties: use the TOTAL row');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_receipt', 'vin', 'Vehicle identification number', 'VIN', 'Refers to unit', 'Count rows; do not add'),
  ('v_receipt', 'receipt_no', 'Which receipt of the unit this is, 1 = first', 'number', 'A return within the re-entry window keeps the number (agreement 6.2)', 'Do not add'),
  ('v_receipt', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_receipt', 'model_name', 'Model name', 'text', 'As received: model_name', 'Do not add'),
  ('v_receipt', 'receipt_local_ts', 'Receipt', 'local timestamp', 'Arrival of the first stay', 'Do not add'),
  ('v_receipt', 'release_local_ts', 'Release. Blank = still on the terminal', 'local timestamp', 'Departure of the last stay', 'Do not add'),
  ('v_receipt', 'stay_qty', 'Times on the terminal within the receipt', 'stays', 'Count', 'Adds up'),
  ('v_receipt', 'receipt_size_class_cd', 'Size class on the date of receipt, which fixes free time', 'code', 'Refers to size_class. Agreement 6.3', 'Do not add'),
  ('v_receipt', 'free_day_qty', 'Free days fixed at receipt', 'days', 'Agreement 6.3', 'Do not add'),
  ('v_receipt', 'dwell_second_qty', 'Receipt to final release, time off the terminal included', 'seconds', 'Subtraction', 'Adds up'),
  ('v_receipt', 'dwell_day_qty', 'Receipt to final release, time off the terminal included', 'days, 1 decimal', 'dwell_second_qty / 86400', 'Do not add; average from dwell_second_qty'),
  ('v_receipt', 'release_final_flag', '1 = the re-entry window had passed by the newest extract, so the release is final', '0 or 1', 'Agreement 6.2', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_dwell', 'period_type_text', 'MONTH, QUARTER or YEAR', 'text', 'Set by the view', 'Do not add'),
  ('v_dwell', 'period_no', 'Period: 2026-04, 2026-Q2 or 2026', 'text', 'From the local date', 'Do not add across period types'),
  ('v_dwell', 'breakdown_text', 'What the row is split by', 'text', 'Set by the view', 'Do not add across breakdowns'),
  ('v_dwell', 'model_cd', 'Model', 'code', 'Refers to model. As received: model_cd', 'Do not add'),
  ('v_dwell', 'model_name', 'Model name, or ''All models''', 'text', 'model', 'Do not add'),
  ('v_dwell', 'release_qty', 'Receipts finally released in the period', 'receipts', 'Count', 'Adds up over months or models'),
  ('v_dwell', 'dwell_day_total_qty', 'Total dwell of those receipts', 'days', 'Sum', 'Adds up over months or models'),
  ('v_dwell', 'average_dwell_day_qty', 'Average dwell', 'days, 1 decimal', 'dwell_day_total_qty / release_qty', 'Do not add. For a longer period divide the totals');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_data_exception', 'exception_type_text', 'Kind of exception', 'text', 'Set by the view', 'Do not add'),
  ('v_data_exception', 'vin', 'VIN on the record, right or wrong', 'VIN', 'From the record', 'Do not add'),
  ('v_data_exception', 'event_id', 'Event', 'number', 'As received: event_id', 'Count rows; do not add'),
  ('v_data_exception', 'detail_text', 'What is wrong and what to look at', 'text', 'Set by the view', 'Do not add');

INSERT INTO md_column (object_name, column_name, definition_text, unit_text, rule_text, additivity_text) VALUES
  ('v_as_of_point', 'as_of_cd', 'Moment the row describes: CURRENT, an invoice number for its cut-off, or a code added in as_of_point', 'code', 'Refers to as_of_point, or set by v_calc_as_of', 'Do not add across moments'),
  ('v_as_of_point', 'as_of_name', 'Description of the moment', 'text', 'Typed in, or set by v_calc_as_of', 'Do not add'),
  ('v_as_of_point', 'terminal_local_ts', 'The moment, Eastern time', 'local timestamp', 'Typed in, or converted from record_ts', 'Do not add'),
  ('v_as_of_point', 'record_ts', 'The moment itself', 'UTC timestamp', 'Typed in, or converted from local time', 'Do not add');
