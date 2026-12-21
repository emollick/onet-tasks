**To:** Andrew Morrison
**From:** Crystal Gonzalez
**Date:** Thursday, May 14, 2026
**Subject:** CS-400 cone drive module, handover

Andrew,

I transfer to the harvest equipment group on Monday, and the cone drive firmware for the CS-400 cone seeder passes to you. The requirements are approved and the interface is agreed, but I have not started the code. Please write the module and its unit tests.

Please hand over three files:

1. `cone_drive.c`, the complete module, written to SRS-0417 Issue B and our coding rules, SWP-012.
2. `test_cone_drive.c`, the host unit tests, including the replay of the April 29 field log.
3. `test_results.txt`, the output of `make test` from the final code.

Piotr Hudson will merge the module into the application firmware on Thursday, May 21. Robert Cooper and Mason Weaver have the bench rig reserved for the following day. Piotr builds against `cone_drive.h` and `bsp_cone.h` as they stand, so please leave both unchanged. He also handles the target build. You need only the host build.

The folder contains:

- `SRS-0417_cone_drive_module.docx`, the requirements
- `SWP-012_C_coding_rules.pdf`
- `CS-400_IO_and_scaling.xlsx`, with signal polarity, scaling and parameter ranges
- `cone_drive.h` and `bsp_cone.h`
- `nv_test.h` and `Makefile`, for the host tests
- `field_log_2026-04-29.csv`, recorded by Mason on the test strip

The SRS sets limits on how the cone must follow the ground wheel but does not prescribe a method. The choice of algorithm is yours. Please explain it in the file header, as SWP-012 requires, because Piotr will maintain the module after release.

Thank you for taking this on.

Crystal Gonzalez
Controls Engineering
Neuse Valley Plot Equipment, Inc., Raleigh, NC
c.gonzalez@neusevalleyplot.com
