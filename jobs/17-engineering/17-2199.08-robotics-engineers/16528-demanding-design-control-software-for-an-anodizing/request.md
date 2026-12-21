**From:** Olivia Banks, Plant Engineering, Jefferson Air Brake Company, Watertown, NY
**To:** Dakota Spencer, Robotics Software, Kestner-Voss Industrial Systems <dspencer@kestnervoss.com>
**Cc:** Gary Kelley <gkelley@kestnervoss.com>
**Date:** Monday, July 13, 2026
**Subject:** Line 4 robot: control software design

Dakota,

PO is through. I need the design for the software that replaces the interim sequence on the Line 4 anodize robot. Kwame Ramirez's PLC group will code straight from it, so it has to stand on its own. Assume nobody gets to ring you.

Two files by Friday, July 24.

**1. Software design description (Word).** How the robot gets dispatched, the modes and states, the handshakes with the robot and rectifiers, interlocks, what happens on every kind of stop, loss of comms and loss of power, how it recovers, and what sits in the safety program and what sits in the standard one. Answer our spec clause by clause. Where you do something different from what we wrote, say what and why.

**2. Design workbook (Excel).**
- One full repeating cycle at the rate and mix in the spec, every robot move, with start time, from, to and drip. Show each tank's time against its process sheet limits.
- State and transition table, and the interlock and stop response table.
- The June 19 stop, replayed with your software running the line. Take the robot and racks as the log has them at 14:20:10 and the reset at 14:24:40. Rack by rack: what moves, in what order, at what time, where it goes, and what we would have lost.

The robot, tanks, rectifiers and guarding are in and paid for. If you need something changed there, tell me on page one, because it goes to a different budget.

Vincent Ward owns the process sheet and Tammy Lee signs for safety. Both will read this, and neither is shy. Put the decisions you need from us in a short list at the front.

Attached: our spec, process sheet, I/O list, cell layout, robot and rectifier interface notes, robot move times, the June 19 log and the NCR.

Olivia
