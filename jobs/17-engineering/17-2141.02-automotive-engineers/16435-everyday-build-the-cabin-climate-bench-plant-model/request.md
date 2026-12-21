**From:** Heather Nichols <heather@dutchkillsmobile.com>
**To:** David Long <david@dutchkillsmobile.com>
**Cc:** Omar Graham, Raul Tesfaye
**Date:** Thursday, March 12, 2026, 8:47 AM
**Subject:** plant model for the CabinHold bench

Hi David,

Happy almost-spring! Omar has the desk bench ready for the CabinHold controller (firmware 0.9.2), but there's nothing on the other end of it yet. Could you build the plant model? Cab, rooftop unit, battery pack, so the controller thinks it's sitting in T-11 on a hot day in the back lot.

Omar's spec is MS-014, attached. It has the signal names his script expects and how close we need to be to the measured data. Raul's truck log from August and his notes are in there too, plus his pack bench log and the Norrvik sheet for the CT-9. Oh, and the controller, the bench script and the seven bench cases, so you can run the whole thing yourself.

What I need back:

- plant_model.py, which should drop straight into Omar's folder and run
- the correlation record as a PDF, like section 6 of the spec describes
- bench_summary.csv from one full run of all seven cases with your model in the loop

Please leave the controller, the cases and the limits as they are. If a case fails, that's fine, that's what the bench is for. Just tell me in your reply which one and what you see the controller doing, so Omar can get going on it. A few lines is plenty.

Tiffany is showing the utility fleet people our bench results on Thursday the 19th, so Tuesday end of day would be lovely. And there are bagels in the kitchen, I over-ordered again.

Thanks!
Heather

Attached: MS-014_plant_model_spec_revB.docx, Norrvik_CT-9_performance_data.pdf, pack_bench_log.csv, truck_log_aug2025.csv, truck_test_notes_raul.txt, ech_controller.py, run_bench.py, test_cases.csv
