# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0147\_results.xlsx

[Open the file](output/26-0147_results.xlsx) · Excel workbook, 62 KB

**Sheet: Summary**

| KM-150 vs KM-120E: results |   |   |   |   |
|---|---|---|---|---|
| Project 26-0147. Every number below is a live formula into the sheets behind it. |   |   |   |   |
| Question | KM-150 | KM-120E roll 26-0688 | KM-120E roll 26-0719 | Comment |
| Voltage decay, µV/h | 7.3889 | 7.191 | 4.2949 | Average of four stacks |
| Slower than KM-150 by |   | 0.0268 | 0.4187 | The second figure is a side effect of the membrane wearing thin |
| 95% range |   | -4% to 9% | 33% to 50% | Zero is inside the range for the steady roll |
| Crossover at 2500 h, worst cell, mA/cm² | 1.414 | 1.8462 | 4.7032 | Limit is 10. New cells start at 1.2 to 1.8 |
| What ends life | voltage | voltage | crossover |   |
| Expected CRP-60 life, h, non-stop at rated load | 8000.06 | 8273.7 | 2988.05 | Projected from 2,500 h of test |
| Cautious life (95% of units should beat it), h | 7247.57 | 7395.04 | 2688.78 | Holds only for rolls like the ones tested |
| Datasheet number, h | 7000 | none | none | KM-120E: no number until new rolls have been tested |
| Pilot CRP-60s west of Hatch (all roll 26-0719) | Run hours | Date |   |   |
| First unit likely to lock out | 2844.34 | 2027-02-28 20:20 |   |   |
| Could be as early as (1 in 20) | 2595.68 | 2027-02-18 11:40 |   |   |
| Swap them by | 2112 | 2027-01-29 08:00 |   |   |
| Sheets |   |   |   |   |
| Elizabeth vs this: step by step from her 36% to the result here |   |   |   |   |
| By stack / Voltage by cell / Crossover by cell: the results themselves, with the as-recorded values beside the ones used |   |   |   |   |
| Comparison: the statistics, and the check that thinning explains the roll difference |   |   |   |   |
| CRP-60 life / Pilot stacks: projections |   |   |   |   |
| Data checks: problems found and what was done |   |   |   |   |
| Sensitivity: other ways of doing it |   |   |   |   |
| Made by analyze\_26-0147.py from the files as delivered. Polarization, LSV and durability values are written in as numbers, and so is the Sensitivity sheet; the rest are formulas. |   |   |   |   |

**Sheet: Elizabeth vs this**

| From 36% to about zero: where the numbers part ways |   |   |   |   |
|---|---|---|---|---|
| Each step changes one thing. Decay in µV/h, average of cells. 1 µV/h is the same as 1 mV per 1,000 h, the unit used in the note. |   |   |   |   |
| Step | KM-150 | KM-120E | KM-120E slower by | What changed and why |
| Elizabeth's sheet, 7 Dec | 8.274 | 5.306 | 0.3587 | Voltage at 0 h minus 2500 h, all cells |
| 1. RTL-2601 at 2500 h left out | 7.3747 | 5.306 | 0.2805 | That curve was run without the overnight recovery every other checkpoint had, which made a KM-150 stack look 8 mV worse. 0 to 2000 h used. |
| 2. RTL-2607 put on a true 80 A | 7.3747 | 5.6784 | 0.23 | The ST-3 sensor read 2.4% low until 17 Sep, so this stack started at 82 A and finished at 80 A. That hid part of its decay. |
| 3. All checkpoints, not just first and last | 7.3889 | 5.7378 | 0.2235 | Slope through up to six points per cell. Less noise, same story. |
| 4a. KM-120E, roll 26-0688 only | 7.3889 | 7.191 | 0.0268 | The roll with a steady membrane. No real difference from KM-150. |
| 4b. KM-120E, roll 26-0719 only | 7.3889 | 4.2949 | 0.4187 | The roll with a thinning membrane. The voltage looks good because the membrane is wearing out. |
| Other differences |   |   |   |   |
| Item | Elizabeth | This analysis |   | Why |
| p value | 0 | 0.3528 |   | 40 cells against 40 treats cells in one stack as separate tests. Here it is 4 stacks against 4, roll 26-0688. |
| Hours to 10% loss, KM-150 | 8133.25 | 8000.06 |   | Close by luck: the faster decay from step 1 stood in for the 8 mV a non-stop unit carries and the test recovers overnight. |
| Hours to 10% loss, KM-120E | 12734.9 | 8273.7 |   | Roll 26-0688 only. Roll 26-0719 stops on crossover first, see next line. |
| Hours to crossover limit, KM-120E | not looked at | 2988.05 |   | 60-cell unit, all roll 26-0719 |
| Worst crossover, KM-150, mA/cm² | 5.17 | 1.414 |   | The 5.17 is an electrical short in RTL-2608 cell 3, not hydrogen. |
| Worst crossover, KM-120E, mA/cm² | 4.851 | 4.7032 |   | Real, and it tripled during the test. A snapshot at 2500 h hides the climb. |

**Sheet: By stack**

| Results by stack |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Decay = slope of cell voltage at 80 A through the checkpoints, averaged over the cells named. Life is for a 60-cell CRP-60 run without a break. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack | MEA | Station | Start voltage, mV | Elizabeth decay, µV/h | Decay here, all cells | Decay, cells of roll 26-0688 | Decay, cells of roll 26-0719 | Recoverable loss, mV | Worst crossover at 2500 h, mA/cm² | Stack resistance 0 h, mΩ | Stack resistance 2500 h, mΩ | Voltage life, h |
| RTL-2601 | KM-150 | ST-1 | 673.22 | 10.812 | 7.218 |   |   | 7.72 | 1.3689 | 5.6363 | 5.6238 | 8185.37 |
| RTL-2603 | KM-150 | ST-3 | 673.77 | 7.632 | 7.596 |   |   | 8.17 | 1.414 | 5.6525 | 5.635 | 7785.28 |
| RTL-2606 | KM-150 | ST-2 | 672.6 | 7.636 | 7.6371 |   |   | 8.32 | 1.4083 | 5.6338 | 5.6162 | 7728.02 |
| RTL-2608 | KM-150 | ST-4 | 672.19 | 7.016 | 7.1046 |   |   | 8.27 | 1.3958 | 5.6363 | 5.6275 | 8301.56 |
| RTL-2602 | KM-120E | ST-2 | 676.13 | 6.284 | 6.3183 | 7.4733 | 4.5857 | 8.35 | 4.1556 | 5.0587 | 4.6212 | 7944.65 |
| RTL-2604 | KM-120E | ST-4 | 675.81 | 4.808 | 4.9394 | 6.7957 | 3.7019 | 8.55 | 4.7032 | 5.0388 | 4.34 | 8732.12 |
| RTL-2605 | KM-120E | ST-1 | 677.34 | 5.668 | 5.8177 | 7.3029 | 4.3326 | 8.21 | 3.3722 | 5.0675 | 4.6162 | 8146.67 |
| RTL-2607 | KM-120E | ST-3 | 677.294 | 4.464 | 5.8758 | 7.1922 | 4.5594 | 8.33 | 4.2621 | 5.0375 | 4.5488 | 8271.37 |
| Voltage life uses the recoverable loss averaged over all stacks ('CRP-60 life'). For KM-120E it uses the roll 26-0688 cells only, because roll 26-0719 cells reach the crossover limit first. |   |   |   |   |   |   |   |   |   |   |   |   |
| Recoverable loss = voltage after the overnight recovery minus the last 24 h on load before it. RTL-2601 excludes 2500 h, where no recovery was run. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack resistance of every KM-120E stack fell while KM-150 stayed flat: the second, independent sign that roll 26-0719 membrane is getting thinner. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Voltage by cell**

| Voltage at 0.80 A/cm² and decay, by cell |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = ST-3 was really carrying 82 A; value re-read from the cell's own curve at a true 80 A. Red = no overnight recovery before the curve; not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Roll 26-0719 is the KM-120E roll whose membrane is thinning. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | As recorded, V |   |   |   |   |   | Used here, V |   |   |   |   |
| Stack | MEA | Roll | Cell | Station | 0 | 500 | 1000 | 1500 | 2000 | 2500 | 0 | 500 | 1000 | 1500 | 2000 |
| RTL-2601 | KM-150 | 25-0412 | 1 | ST-1 | 0.6705 | 0.6665 | 0.6621 | 0.6582 | 0.6549 | 0.6414 | 0.6705 | 0.6665 | 0.6621 | 0.6582 | 0.6549 |
| RTL-2601 | KM-150 | 25-0412 | 2 | ST-1 | 0.6736 | 0.6691 | 0.6645 | 0.6608 | 0.6571 | 0.646 | 0.6736 | 0.6691 | 0.6645 | 0.6608 | 0.6571 |
| RTL-2601 | KM-150 | 25-0455 | 3 | ST-1 | 0.6746 | 0.6707 | 0.6673 | 0.6637 | 0.6607 | 0.6481 | 0.6746 | 0.6707 | 0.6673 | 0.6637 | 0.6607 |
| RTL-2601 | KM-150 | 25-0455 | 4 | ST-1 | 0.6743 | 0.6705 | 0.667 | 0.6625 | 0.6599 | 0.6473 | 0.6743 | 0.6705 | 0.667 | 0.6625 | 0.6599 |
| RTL-2601 | KM-150 | 25-0412 | 5 | ST-1 | 0.6764 | 0.6716 | 0.6692 | 0.665 | 0.6619 | 0.6491 | 0.6764 | 0.6716 | 0.6692 | 0.665 | 0.6619 |
| RTL-2601 | KM-150 | 25-0412 | 6 | ST-1 | 0.6721 | 0.6696 | 0.6666 | 0.6622 | 0.6598 | 0.6478 | 0.6721 | 0.6696 | 0.6666 | 0.6622 | 0.6598 |
| RTL-2601 | KM-150 | 25-0455 | 7 | ST-1 | 0.6732 | 0.668 | 0.667 | 0.6629 | 0.6606 | 0.6489 | 0.6732 | 0.668 | 0.667 | 0.6629 | 0.6606 |
| RTL-2601 | KM-150 | 25-0455 | 8 | ST-1 | 0.67 | 0.6665 | 0.6644 | 0.6616 | 0.6596 | 0.6482 | 0.67 | 0.6665 | 0.6644 | 0.6616 | 0.6596 |
| RTL-2601 | KM-150 | 25-0412 | 9 | ST-1 | 0.6778 | 0.673 | 0.6697 | 0.6651 | 0.6624 | 0.6486 | 0.6778 | 0.673 | 0.6697 | 0.6651 | 0.6624 |
| RTL-2601 | KM-150 | 25-0455 | 10 | ST-1 | 0.6697 | 0.6639 | 0.6597 | 0.6551 | 0.651 | 0.6365 | 0.6697 | 0.6639 | 0.6597 | 0.6551 | 0.651 |
| RTL-2603 | KM-150 | 25-0455 | 1 | ST-3 | 0.6743 | 0.6691 | 0.665 | 0.6596 | 0.6548 | 0.65 | 0.6743 | 0.6691 | 0.665 | 0.6596 | 0.6548 |
| RTL-2603 | KM-150 | 25-0412 | 2 | ST-3 | 0.6751 | 0.6698 | 0.6663 | 0.6623 | 0.6585 | 0.6556 | 0.6751 | 0.6698 | 0.6663 | 0.6623 | 0.6585 |
| RTL-2603 | KM-150 | 25-0412 | 3 | ST-3 | 0.6717 | 0.6684 | 0.6658 | 0.6625 | 0.6599 | 0.6561 | 0.6717 | 0.6684 | 0.6658 | 0.6625 | 0.6599 |
| RTL-2603 | KM-150 | 25-0412 | 4 | ST-3 | 0.6778 | 0.6734 | 0.6707 | 0.667 | 0.6636 | 0.6604 | 0.6778 | 0.6734 | 0.6707 | 0.667 | 0.6636 |
| RTL-2603 | KM-150 | 25-0455 | 5 | ST-3 | 0.6753 | 0.6709 | 0.6678 | 0.6628 | 0.6601 | 0.6568 | 0.6753 | 0.6709 | 0.6678 | 0.6628 | 0.6601 |
| RTL-2603 | KM-150 | 25-0455 | 6 | ST-3 | 0.6718 | 0.6657 | 0.6629 | 0.6586 | 0.6552 | 0.6511 | 0.6718 | 0.6657 | 0.6629 | 0.6586 | 0.6552 |
| RTL-2603 | KM-150 | 25-0412 | 7 | ST-3 | 0.6782 | 0.6743 | 0.6711 | 0.6658 | 0.6621 | 0.6591 | 0.6782 | 0.6743 | 0.6711 | 0.6658 | 0.6621 |
| RTL-2603 | KM-150 | 25-0455 | 8 | ST-3 | 0.672 | 0.6685 | 0.6656 | 0.6625 | 0.6588 | 0.6562 | 0.672 | 0.6685 | 0.6656 | 0.6625 | 0.6588 |
| RTL-2603 | KM-150 | 25-0455 | 9 | ST-3 | 0.6744 | 0.6696 | 0.6665 | 0.6623 | 0.6592 | 0.6561 | 0.6744 | 0.6696 | 0.6665 | 0.6623 | 0.6592 |
| RTL-2603 | KM-150 | 25-0412 | 10 | ST-3 | 0.6671 | 0.6621 | 0.6586 | 0.6534 | 0.649 | 0.6455 | 0.6671 | 0.6621 | 0.6586 | 0.6534 | 0.649 |
| RTL-2606 | KM-150 | 25-0412 | 1 | ST-2 | 0.6697 | 0.6658 | 0.6618 | 0.6583 | 0.6538 | 0.6499 | 0.6697 | 0.6658 | 0.6618 | 0.6583 | 0.6538 |
| RTL-2606 | KM-150 | 25-0455 | 2 | ST-2 | 0.6758 | 0.6729 | 0.6692 | 0.665 | 0.6612 | 0.6575 | 0.6758 | 0.6729 | 0.6692 | 0.665 | 0.6612 |
| RTL-2606 | KM-150 | 25-0412 | 3 | ST-2 | 0.6737 | 0.6699 | 0.6662 | 0.6625 | 0.6593 | 0.6543 | 0.6737 | 0.6699 | 0.6662 | 0.6625 | 0.6593 |
| RTL-2606 | KM-150 | 25-0455 | 4 | ST-2 | 0.6756 | 0.6727 | 0.6694 | 0.6654 | 0.6618 | 0.658 | 0.6756 | 0.6727 | 0.6694 | 0.6654 | 0.6618 |
| RTL-2606 | KM-150 | 25-0412 | 5 | ST-2 | 0.6765 | 0.6735 | 0.6704 | 0.6675 | 0.6647 | 0.6612 | 0.6765 | 0.6735 | 0.6704 | 0.6675 | 0.6647 |
| RTL-2606 | KM-150 | 25-0455 | 6 | ST-2 | 0.6722 | 0.6682 | 0.6654 | 0.661 | 0.6574 | 0.6537 | 0.6722 | 0.6682 | 0.6654 | 0.661 | 0.6574 |
| RTL-2606 | KM-150 | 25-0455 | 7 | ST-2 | 0.6729 | 0.6704 | 0.6662 | 0.6637 | 0.6588 | 0.6553 | 0.6729 | 0.6704 | 0.6662 | 0.6637 | 0.6588 |
| RTL-2606 | KM-150 | 25-0412 | 8 | ST-2 | 0.6697 | 0.6661 | 0.6625 | 0.6577 | 0.6542 | 0.6493 | 0.6697 | 0.6661 | 0.6625 | 0.6577 | 0.6542 |
| RTL-2606 | KM-150 | 25-0412 | 9 | ST-2 | 0.6725 | 0.6683 | 0.6642 | 0.6597 | 0.6547 | 0.6501 | 0.6725 | 0.6683 | 0.6642 | 0.6597 | 0.6547 |
| RTL-2606 | KM-150 | 25-0455 | 10 | ST-2 | 0.6674 | 0.6632 | 0.659 | 0.6556 | 0.6504 | 0.6458 | 0.6674 | 0.6632 | 0.659 | 0.6556 | 0.6504 |
| RTL-2608 | KM-150 | 25-0455 | 1 | ST-4 | 0.6696 | 0.6654 | 0.661 | 0.6583 | 0.6537 | 0.6506 | 0.6696 | 0.6654 | 0.661 | 0.6583 | 0.6537 |
| RTL-2608 | KM-150 | 25-0412 | 2 | ST-4 | 0.6716 | 0.669 | 0.6636 | 0.6604 | 0.6568 | 0.6536 | 0.6716 | 0.669 | 0.6636 | 0.6604 | 0.6568 |
| RTL-2608 | KM-150 | 25-0455 | 3 | ST-4 | 0.6763 | 0.6736 | 0.6701 | 0.6668 | 0.6639 | 0.6614 | 0.6763 | 0.6736 | 0.6701 | 0.6668 | 0.6639 |
| RTL-2608 | KM-150 | 25-0412 | 4 | ST-4 | 0.6743 | 0.6723 | 0.6668 | 0.6647 | 0.661 | 0.6579 | 0.6743 | 0.6723 | 0.6668 | 0.6647 | 0.661 |
| RTL-2608 | KM-150 | 25-0455 | 5 | ST-4 | 0.6741 | 0.6713 | 0.6676 | 0.6642 | 0.6596 | 0.6564 | 0.6741 | 0.6713 | 0.6676 | 0.6642 | 0.6596 |
| RTL-2608 | KM-150 | 25-0412 | 6 | ST-4 | 0.6752 | 0.6717 | 0.6665 | 0.6625 | 0.6577 | 0.6544 | 0.6752 | 0.6717 | 0.6665 | 0.6625 | 0.6577 |
| RTL-2608 | KM-150 | 25-0412 | 7 | ST-4 | 0.6689 | 0.6661 | 0.6627 | 0.6608 | 0.6566 | 0.6541 | 0.6689 | 0.6661 | 0.6627 | 0.6608 | 0.6566 |
| RTL-2608 | KM-150 | 25-0455 | 8 | ST-4 | 0.6728 | 0.6702 | 0.6675 | 0.6645 | 0.6614 | 0.6584 | 0.6728 | 0.6702 | 0.6675 | 0.6645 | 0.6614 |
| RTL-2608 | KM-150 | 25-0455 | 9 | ST-4 | 0.6734 | 0.6703 | 0.6669 | 0.6636 | 0.6598 | 0.656 | 0.6734 | 0.6703 | 0.6669 | 0.6636 | 0.6598 |
| RTL-2608 | KM-150 | 25-0412 | 10 | ST-4 | 0.6657 | 0.6607 | 0.6557 | 0.6529 | 0.6479 | 0.6437 | 0.6657 | 0.6607 | 0.6557 | 0.6529 | 0.6479 |
| RTL-2602 | KM-120E | 26-0719 | 1 | ST-2 | 0.6731 | 0.671 | 0.668 | 0.6652 | 0.663 | 0.66 | 0.6731 | 0.671 | 0.668 | 0.6652 | 0.663 |
| RTL-2602 | KM-120E | 26-0688 | 2 | ST-2 | 0.6799 | 0.6767 | 0.6718 | 0.6678 | 0.665 | 0.6614 | 0.6799 | 0.6767 | 0.6718 | 0.6678 | 0.665 |
| RTL-2602 | KM-120E | 26-0688 | 3 | ST-2 | 0.6756 | 0.6726 | 0.6683 | 0.6642 | 0.662 | 0.6574 | 0.6756 | 0.6726 | 0.6683 | 0.6642 | 0.662 |
| RTL-2602 | KM-120E | 26-0719 | 4 | ST-2 | 0.6757 | 0.674 | 0.6716 | 0.6704 | 0.6675 | 0.6647 | 0.6757 | 0.674 | 0.6716 | 0.6704 | 0.6675 |
| RTL-2602 | KM-120E | 26-0719 | 5 | ST-2 | 0.6768 | 0.675 | 0.6734 | 0.6701 | 0.6683 | 0.6655 | 0.6768 | 0.675 | 0.6734 | 0.6701 | 0.6683 |
| RTL-2602 | KM-120E | 26-0688 | 6 | ST-2 | 0.6754 | 0.6718 | 0.6679 | 0.664 | 0.6607 | 0.656 | 0.6754 | 0.6718 | 0.6679 | 0.664 | 0.6607 |
| RTL-2602 | KM-120E | 26-0688 | 7 | ST-2 | 0.6772 | 0.674 | 0.6702 | 0.6666 | 0.663 | 0.66 | 0.6772 | 0.674 | 0.6702 | 0.6666 | 0.663 |
| RTL-2602 | KM-120E | 26-0719 | 8 | ST-2 | 0.6761 | 0.6738 | 0.6724 | 0.6696 | 0.6682 | 0.6654 | 0.6761 | 0.6738 | 0.6724 | 0.6696 | 0.6682 |
| RTL-2602 | KM-120E | 26-0688 | 9 | ST-2 | 0.6775 | 0.6747 | 0.6706 | 0.6672 | 0.6629 | 0.6601 | 0.6775 | 0.6747 | 0.6706 | 0.6672 | 0.6629 |
| RTL-2602 | KM-120E | 26-0688 | 10 | ST-2 | 0.674 | 0.671 | 0.6665 | 0.6622 | 0.6584 | 0.6537 | 0.674 | 0.671 | 0.6665 | 0.6622 | 0.6584 |
| RTL-2604 | KM-120E | 26-0688 | 1 | ST-4 | 0.6728 | 0.6692 | 0.6651 | 0.6616 | 0.6566 | 0.6529 | 0.6728 | 0.6692 | 0.6651 | 0.6616 | 0.6566 |
| RTL-2604 | KM-120E | 26-0719 | 2 | ST-4 | 0.6741 | 0.674 | 0.6729 | 0.6725 | 0.6697 | 0.6694 | 0.6741 | 0.674 | 0.6729 | 0.6725 | 0.6697 |
| RTL-2604 | KM-120E | 26-0719 | 3 | ST-4 | 0.6748 | 0.6742 | 0.6708 | 0.6691 | 0.6661 | 0.6647 | 0.6748 | 0.6742 | 0.6708 | 0.6691 | 0.6661 |
| RTL-2604 | KM-120E | 26-0688 | 4 | ST-4 | 0.6782 | 0.6753 | 0.672 | 0.6678 | 0.664 | 0.6602 | 0.6782 | 0.6753 | 0.672 | 0.6678 | 0.664 |
| RTL-2604 | KM-120E | 26-0719 | 5 | ST-4 | 0.6779 | 0.6767 | 0.6736 | 0.6709 | 0.6683 | 0.667 | 0.6779 | 0.6767 | 0.6736 | 0.6709 | 0.6683 |

… (25 more rows and more columns in the original file)

**Sheet: Crossover by cell**

| Hydrogen crossover, by cell (mA/cm²) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crossover = LSV current with the electrical-short part taken out (straight line from 0.35 to 0.60 V, read at 0 V). Limit is 10 in any one cell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours to limit: 1/crossover is fitted with a straight line, the pattern of a membrane thinning at a steady pace. Shown for roll 26-0719 only; the other rolls show next to no growth. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Elizabeth | Crossover, short removed |   |   |   |   |   |   |   | 1 / crossover |   |   |
| Stack | MEA | Roll | Cell | Reading at 0.4 V, 2500 h | 0 | 500 | 1000 | 1500 | 2000 | 2500 | Short at 2500 h, mA/cm² per V | Growth 0 to 2500 h | 0 | 500 | 1000 |
| RTL-2601 | KM-150 | 25-0412 | 1 | 1.441 | 1.241 | 1.2787 | 1.3067 | 1.3164 | 1.2844 | 1.3135 | 0.298 | 0.0725 | 0.8058 | 0.782 | 0.7653 |
| RTL-2601 | KM-150 | 25-0412 | 2 | 1.424 | 1.2917 | 1.2792 | 1.268 | 1.2888 | 1.3485 | 1.3214 | 0.276 | 0.0297 | 0.7742 | 0.7817 | 0.7886 |
| RTL-2601 | KM-150 | 25-0455 | 3 | 1.394 | 1.2741 | 1.2764 | 1.2386 | 1.2787 | 1.3072 | 1.2955 | 0.244 | 0.0214 | 0.7849 | 0.7835 | 0.8074 |
| RTL-2601 | KM-150 | 25-0455 | 4 | 1.608 | 1.3203 | 1.3364 | 1.3264 | 1.3371 | 1.3626 | 1.3689 | 0.545 | 0.0486 | 0.7574 | 0.7483 | 0.7539 |
| RTL-2601 | KM-150 | 25-0412 | 5 | 1.392 | 1.2198 | 1.2488 | 1.2616 | 1.2525 | 1.2561 | 1.2607 | 0.308 | 0.0409 | 0.8198 | 0.8008 | 0.7926 |
| RTL-2601 | KM-150 | 25-0412 | 6 | 1.399 | 1.2474 | 1.2829 | 1.2469 | 1.2812 | 1.2807 | 1.2521 | 0.357 | 0.0047 | 0.8017 | 0.7795 | 0.802 |
| RTL-2601 | KM-150 | 25-0455 | 7 | 1.39 | 1.2249 | 1.2301 | 1.2831 | 1.2981 | 1.274 | 1.272 | 0.306 | 0.0471 | 0.8164 | 0.8129 | 0.7794 |
| RTL-2601 | KM-150 | 25-0455 | 8 | 1.351 | 1.1745 | 1.2659 | 1.2358 | 1.2571 | 1.2399 | 1.2693 | 0.214 | 0.0948 | 0.8514 | 0.79 | 0.8092 |
| RTL-2601 | KM-150 | 25-0412 | 9 | 1.466 | 1.2727 | 1.308 | 1.3362 | 1.3003 | 1.3456 | 1.3391 | 0.251 | 0.0664 | 0.7857 | 0.7645 | 0.7484 |
| RTL-2601 | KM-150 | 25-0455 | 10 | 1.352 | 1.2384 | 1.2659 | 1.2571 | 1.2614 | 1.2881 | 1.2606 | 0.237 | 0.0222 | 0.8075 | 0.79 | 0.7955 |
| RTL-2603 | KM-150 | 25-0455 | 1 | 1.457 | 1.3104 | 1.2931 | 1.3237 | 1.344 | 1.3382 | 1.3606 | 0.226 | 0.0502 | 0.7631 | 0.7733 | 0.7555 |
| RTL-2603 | KM-150 | 25-0412 | 2 | 1.37 | 1.2456 | 1.2329 | 1.2606 | 1.2584 | 1.3 | 1.2656 | 0.264 | 0.02 | 0.8028 | 0.8111 | 0.7933 |
| RTL-2603 | KM-150 | 25-0412 | 3 | 1.486 | 1.2785 | 1.2937 | 1.2806 | 1.3333 | 1.2908 | 1.3567 | 0.349 | 0.0782 | 0.7822 | 0.773 | 0.7809 |
| RTL-2603 | KM-150 | 25-0412 | 4 | 1.414 | 1.2795 | 1.2491 | 1.282 | 1.2849 | 1.3133 | 1.2733 | 0.337 | -0.0062 | 0.7816 | 0.8006 | 0.78 |
| RTL-2603 | KM-150 | 25-0455 | 5 | 1.33 | 1.2578 | 1.2217 | 1.2058 | 1.2288 | 1.2778 | 1.2405 | 0.243 | -0.0173 | 0.795 | 0.8185 | 0.8293 |
| RTL-2603 | KM-150 | 25-0455 | 6 | 1.541 | 1.3208 | 1.2947 | 1.2825 | 1.2899 | 1.3353 | 1.332 | 0.485 | 0.0112 | 0.7571 | 0.7724 | 0.7797 |
| RTL-2603 | KM-150 | 25-0412 | 7 | 1.435 | 1.2715 | 1.2981 | 1.2797 | 1.2966 | 1.3283 | 1.3405 | 0.247 | 0.069 | 0.7865 | 0.7704 | 0.7814 |
| RTL-2603 | KM-150 | 25-0455 | 8 | 1.552 | 1.3496 | 1.3876 | 1.3821 | 1.3992 | 1.4069 | 1.414 | 0.309 | 0.0644 | 0.741 | 0.7207 | 0.7235 |
| RTL-2603 | KM-150 | 25-0455 | 9 | 1.448 | 1.2636 | 1.2987 | 1.2557 | 1.3092 | 1.3391 | 1.3415 | 0.256 | 0.0779 | 0.7914 | 0.77 | 0.7964 |
| RTL-2603 | KM-150 | 25-0412 | 10 | 1.406 | 1.2466 | 1.3007 | 1.279 | 1.2796 | 1.3218 | 1.3296 | 0.211 | 0.083 | 0.8022 | 0.7688 | 0.7819 |
| RTL-2606 | KM-150 | 25-0412 | 1 | 1.426 | 1.3012 | 1.2501 | 1.3062 | 1.2989 | 1.3326 | 1.3118 | 0.292 | 0.0106 | 0.7685 | 0.7999 | 0.7656 |
| RTL-2606 | KM-150 | 25-0455 | 2 | 1.477 | 1.2154 | 1.2477 | 1.2624 | 1.2783 | 1.3287 | 1.3208 | 0.374 | 0.1054 | 0.8228 | 0.8015 | 0.7921 |
| RTL-2606 | KM-150 | 25-0412 | 3 | 1.388 | 1.2419 | 1.2455 | 1.2688 | 1.2548 | 1.2741 | 1.2713 | 0.289 | 0.0294 | 0.8052 | 0.8029 | 0.7881 |
| RTL-2606 | KM-150 | 25-0455 | 4 | 1.456 | 1.2781 | 1.2991 | 1.2911 | 1.3379 | 1.3327 | 1.3694 | 0.228 | 0.0913 | 0.7824 | 0.7698 | 0.7745 |
| RTL-2606 | KM-150 | 25-0412 | 5 | 1.357 | 1.2566 | 1.2757 | 1.2663 | 1.2941 | 1.2757 | 1.2857 | 0.22 | 0.0291 | 0.7958 | 0.7839 | 0.7897 |
| RTL-2606 | KM-150 | 25-0455 | 6 | 1.625 | 1.3542 | 1.3417 | 1.3935 | 1.3377 | 1.3833 | 1.4083 | 0.531 | 0.0541 | 0.7384 | 0.7453 | 0.7176 |
| RTL-2606 | KM-150 | 25-0455 | 7 | 1.378 | 1.2548 | 1.2554 | 1.2737 | 1.2681 | 1.2586 | 1.2858 | 0.221 | 0.031 | 0.7969 | 0.7966 | 0.7851 |
| RTL-2606 | KM-150 | 25-0412 | 8 | 1.409 | 1.2696 | 1.2694 | 1.2758 | 1.2846 | 1.2774 | 1.2997 | 0.239 | 0.0301 | 0.7876 | 0.7878 | 0.7838 |
| RTL-2606 | KM-150 | 25-0412 | 9 | 1.397 | 1.2499 | 1.2522 | 1.2243 | 1.225 | 1.2679 | 1.267 | 0.303 | 0.0171 | 0.8001 | 0.7986 | 0.8168 |
| RTL-2606 | KM-150 | 25-0455 | 10 | 1.382 | 1.2546 | 1.2483 | 1.2535 | 1.2482 | 1.2634 | 1.3277 | 0.131 | 0.0731 | 0.7971 | 0.8011 | 0.7978 |
| RTL-2608 | KM-150 | 25-0455 | 1 | 1.458 | 1.3307 | 1.3405 | 1.3165 | 1.3315 | 1.321 | 1.3567 | 0.277 | 0.026 | 0.7515 | 0.746 | 0.7596 |
| RTL-2608 | KM-150 | 25-0412 | 2 | 1.489 | 1.2827 | 1.2851 | 1.2723 | 1.2651 | 1.2788 | 1.3013 | 0.532 | 0.0186 | 0.7796 | 0.7781 | 0.786 |
| RTL-2608 | KM-150 | 25-0455 | 3 | 5.17 | 1.2574 | 1.2555 | 1.3021 | 1.3599 | 1.3121 | 1.2709 | 9.733 | 0.0135 | 0.7953 | 0.7965 | 0.768 |
| RTL-2608 | KM-150 | 25-0412 | 4 | 1.459 | 1.2368 | 1.2618 | 1.2196 | 1.2996 | 1.2856 | 1.3284 | 0.316 | 0.0916 | 0.8085 | 0.7925 | 0.8199 |
| RTL-2608 | KM-150 | 25-0455 | 5 | 1.403 | 1.3106 | 1.3242 | 1.3175 | 1.296 | 1.293 | 1.3155 | 0.206 | 0.0049 | 0.763 | 0.7552 | 0.759 |
| RTL-2608 | KM-150 | 25-0412 | 6 | 1.438 | 1.2176 | 1.2253 | 1.2616 | 1.2423 | 1.2942 | 1.2681 | 0.44 | 0.0505 | 0.8213 | 0.8161 | 0.7926 |
| RTL-2608 | KM-150 | 25-0412 | 7 | 1.367 | 1.2766 | 1.2741 | 1.2932 | 1.2631 | 1.2804 | 1.284 | 0.193 | 0.0074 | 0.7833 | 0.7849 | 0.7733 |
| RTL-2608 | KM-150 | 25-0455 | 8 | 1.41 | 1.2698 | 1.2919 | 1.2852 | 1.2951 | 1.2806 | 1.29 | 0.323 | 0.0202 | 0.7875 | 0.7741 | 0.7781 |
| RTL-2608 | KM-150 | 25-0455 | 9 | 1.459 | 1.2748 | 1.2584 | 1.2642 | 1.2602 | 1.2885 | 1.2867 | 0.436 | 0.0119 | 0.7844 | 0.7947 | 0.791 |
| RTL-2608 | KM-150 | 25-0412 | 10 | 1.495 | 1.3429 | 1.3509 | 1.3293 | 1.3861 | 1.3689 | 1.3958 | 0.224 | 0.0529 | 0.7447 | 0.7402 | 0.7523 |
| RTL-2602 | KM-120E | 26-0719 | 1 | 3.252 | 1.7252 | 1.8719 | 2.0468 | 2.3107 | 2.6755 | 3.0738 | 0.473 | 1.3486 | 0.5796 | 0.5342 | 0.4886 |
| RTL-2602 | KM-120E | 26-0688 | 2 | 1.818 | 1.6459 | 1.6548 | 1.7429 | 1.7422 | 1.7277 | 1.773 | 0.145 | 0.1271 | 0.6076 | 0.6043 | 0.5738 |
| RTL-2602 | KM-120E | 26-0688 | 3 | 1.798 | 1.6118 | 1.6274 | 1.6206 | 1.6808 | 1.6684 | 1.6767 | 0.332 | 0.0649 | 0.6204 | 0.6145 | 0.6171 |
| RTL-2602 | KM-120E | 26-0719 | 4 | 3.989 | 1.7293 | 1.9341 | 2.2704 | 2.5978 | 3.2114 | 3.9445 | 0.164 | 2.2152 | 0.5783 | 0.517 | 0.4405 |
| RTL-2602 | KM-120E | 26-0719 | 5 | 4.204 | 1.6734 | 1.8856 | 2.1969 | 2.5757 | 3.1898 | 4.1556 | 0.112 | 2.4822 | 0.5976 | 0.5303 | 0.4552 |
| RTL-2602 | KM-120E | 26-0688 | 6 | 1.917 | 1.7325 | 1.7682 | 1.7627 | 1.7466 | 1.7775 | 1.7905 | 0.302 | 0.058 | 0.5772 | 0.5655 | 0.5673 |
| RTL-2602 | KM-120E | 26-0688 | 7 | 1.901 | 1.6981 | 1.7562 | 1.7241 | 1.7407 | 1.737 | 1.7673 | 0.331 | 0.0692 | 0.5889 | 0.5694 | 0.58 |
| RTL-2602 | KM-120E | 26-0719 | 8 | 2.772 | 1.6253 | 1.7231 | 1.9165 | 2.087 | 2.3616 | 2.6968 | 0.212 | 1.0715 | 0.6153 | 0.5803 | 0.5218 |
| RTL-2602 | KM-120E | 26-0688 | 9 | 1.885 | 1.7484 | 1.7365 | 1.7535 | 1.8188 | 1.8058 | 1.7659 | 0.299 | 0.0175 | 0.572 | 0.5759 | 0.5703 |
| RTL-2602 | KM-120E | 26-0688 | 10 | 1.937 | 1.6886 | 1.7465 | 1.7423 | 1.8172 | 1.7988 | 1.8462 | 0.209 | 0.1576 | 0.5922 | 0.5726 | 0.574 |
| RTL-2604 | KM-120E | 26-0688 | 1 | 1.906 | 1.6589 | 1.6608 | 1.6679 | 1.7325 | 1.7357 | 1.7385 | 0.443 | 0.0796 | 0.6028 | 0.6021 | 0.5996 |
| RTL-2604 | KM-120E | 26-0719 | 2 | 4.851 | 1.6133 | 1.8212 | 2.1791 | 2.6762 | 3.3192 | 4.7032 | 0.37 | 3.0899 | 0.6198 | 0.5491 | 0.4589 |
| RTL-2604 | KM-120E | 26-0719 | 3 | 3.711 | 1.6777 | 1.8734 | 2.1781 | 2.4437 | 2.955 | 3.5567 | 0.369 | 1.879 | 0.5961 | 0.5338 | 0.4591 |
| RTL-2604 | KM-120E | 26-0688 | 4 | 1.881 | 1.7262 | 1.7664 | 1.7322 | 1.7703 | 1.7759 | 1.7595 | 0.324 | 0.0333 | 0.5793 | 0.5661 | 0.5773 |
| RTL-2604 | KM-120E | 26-0719 | 5 | 3.394 | 1.5964 | 1.7834 | 2.0077 | 2.2858 | 2.6795 | 3.2378 | 0.301 | 1.6414 | 0.6264 | 0.5607 | 0.4981 |

… (25 more rows and more columns in the original file)

**Sheet: Comparison**

| Is KM-120E really slower? Statistics with the stack as the unit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ten cells in one stack share one station, one build and one history, so they are not ten independent tests. There are 4 stacks per MEA, not 40 cells. |   |   |   |   |   |   |   |   |
| Group | Stack 1 | Stack 2 | Stack 3 | Stack 4 | Mean, µV/h | SD between stacks | Number of stacks |   |
| KM-150 | 7.218 | 7.596 | 7.6371 | 7.1046 | 7.3889 | 0.2674 | 4 |   |
| KM-120E, all cells | 6.3183 | 4.9394 | 5.8177 | 5.8758 | 5.7378 | 0.5773 | 4 |   |
| KM-120E, roll 26-0688 cells only (steady membrane) | 7.4733 | 6.7957 | 7.3029 | 7.1922 | 7.191 | 0.2878 | 4 |   |
| KM-120E, roll 26-0719 cells only (thinning membrane) | 4.5857 | 3.7019 | 4.3326 | 4.5594 | 4.2949 | 0.4113 | 4 |   |
| Slower than KM-150 by | Difference, µV/h | Std. error | Deg. of freedom | 95% low | 95% high | Percent slower | 95% range, % | p value |
| KM-120E, all cells | 1.6511 | 0.3181 | 4.231 | 0.7679 | 2.5343 | 0.2235 | 10% to 34% | 0.0056 |
| KM-120E, roll 26-0688 | 0.1979 | 0.1964 | 5.968 | -0.2828 | 0.6786 | 0.0268 | -4% to 9% | 0.3528 |
| KM-120E, roll 26-0719 | 3.094 | 0.2453 | 5.1517 | 2.4634 | 3.7246 | 0.4187 | 33% to 50% | 0 |
| Roll 26-0719 vs roll 26-0688, inside the same four stacks | 2.8961 |   |   |   |   |   |   | 0.0001 |
| How to read it |   |   |   |   |   |   |   |   |
| All of KM-120E's apparent advantage sits in roll 26-0719. The roll 26-0688 cells, in the same stacks on the same days, decay at KM-150's pace. |   |   |   |   |   |   |   |   |
| Why a wearing membrane looks good: a thinner membrane has less electrical resistance, which props up the voltage. 'Thinning check' below shows the size is right. |   |   |   |   |   |   |   |   |
| Two rolls are two samples of Corvane's process, whatever the number of cells. One of two went bad; the 95% range for the share of bad rolls is 1% to 99%. The test cannot say what the January rolls will do. |   |   |   |   |   |   |   |   |
| Thinning check: does the fall in stack resistance explain the roll difference? |   |   |   |   |   |   |   |   |
| Stack | Cells of roll 26-0719 | Resistance fall, mΩ | Fall expected from crossover, mΩ | Voltage propped up per thinning cell, mV | Same, µV/h |   |   |   |
| RTL-2602 | 4 | 0.4375 | 0.47 | 8.75 | 3.5 |   |   |   |
| RTL-2604 | 6 | 0.6987 | 0.787 | 9.3167 | 3.7267 |   |   |   |
| RTL-2605 | 5 | 0.4512 | 0.505 | 7.22 | 2.888 |   |   |   |
| RTL-2607 | 5 | 0.4888 | 0.566 | 7.82 | 3.128 |   |   |   |
| Average |   | 0.5191 | 0.582 | 8.2767 | 3.3107 |   |   |   |
| Expected fall: 12 µm membrane at 19.6 µΩ per µm per cell (from the 15 vs 12 µm resistance difference at 0 h), thinned in proportion to 1/crossover. The meter and the LSV agree within about 12% on average. |   |   |   |   |   |   |   |   |
| The resistance effect is as large as the whole decay gap between the two rolls (first table), so there is no sign of a better catalyst layer. |   |   |   |   |   |   |   |   |

**Sheet: CRP-60 life**

| Hours to expect from a CRP-60 |   |   |   |   |   |
|---|---|---|---|---|---|
| Two limits, whichever comes first: mean voltage down 10%, or any one cell at 10 mA/cm² crossover (RTL-TP-0412 section 3). |   |   |   |   |   |
| 1. Voltage limit |   |   |   |   |   |
| Input | Value |   |   |   | Where it comes from |
| Recoverable loss that a non-stop unit carries, mV | 8.24 |   |   |   | Levels off within a 500 h stretch, same at every checkpoint |
| Allowed voltage loss | 0.1 |   |   |   | RTL-TP-0412 section 3 |
| Hours to 10% voltage loss = (10% of start voltage - recoverable loss) / decay | Stack 1 | Stack 2 | Stack 3 | Stack 4 |   |
| KM-150 | 8185.37 | 7785.28 | 7728.02 | 8301.56 |   |
| KM-120E if every roll behaved like 26-0688 | 7944.65 | 8732.12 | 8146.67 | 8271.37 |   |
|   | KM-150 | KM-120E, roll 26-0688 |   |   |   |
| Expected life, h (mean of four stacks) | 8000.06 | 8273.7 |   |   |   |
| Life that 95% of new stacks should beat, h | 7247.57 | 7395.04 |   |   | Prediction limit from 4 stacks; assumes decay stays straight past 2,500 h |
| Same, if the unit got a full overnight recovery before being judged, h | 9107.48 | 9409.55 |   |   | Not how a CRP-60 runs; shown for comparison with Elizabeth |
| Voltage loss at 10,000 h | 0.122 | 0.1185 |   |   | Over 10% means 10,000 h is not supported |
| Decay needed to reach 10,000 h, µV/h | 5.9055 | 5.9424 |   |   | Measured values are on 'Comparison' |
| Datasheet number I would stand behind, h | 7000 | none |   |   | Rounded down; label it a projection from 2,500 h tests |
| 2. Crossover limit, KM-120E roll 26-0719 |   |   |   |   |   |
| Pace of thinning (fall in 1/crossover per 1000 h) | Value |   |   |   | Note |
| Mean of 20 cells | 0.1214 |   |   |   | 'Crossover by cell' |
| Spread between cells (SD) | 0.0222 |   |   |   |   |
| 1/crossover at start, mean | 0.6135 |   |   |   |   |
| First of the 20 tested cells to reach the limit, h | 3200.08 |   |   |   |   |
| Typical tested cell, h | 4174.66 |   |   |   |   |
| The worst cell sets the life, so more cells means an earlier stop | Likely, h | Early (1 in 20), h | Late (1 in 20), h |   |   |
| One CRP-60 (60 cells, all roll 26-0719) | 2988.05 | 2688.78 | 3246.17 |   | Bell-curve spread between cells assumed |
| First of the three pilot CRP-60s (180 cells) | 2844.34 | 2595.68 | 3043.79 |   |   |
| No tested cell got past 4.7 mA/cm². The climb from there to 10 is a projection. |   |   |   |   |   |
| KM-150 and roll 26-0688 crossover |   |   |   |   |   |
| Largest value in any cell at 2500 h, mA/cm² | KM-150 | KM-120E, roll 26-0688 |   |   |   |
| Worst cell | 1.414 | 1.8462 |   |   | Limit is 10 |
| Largest growth over 2500 h | 0.1054 | 0.1576 |   |   | At this pace voltage, not crossover, ends life |
| What this cannot tell you: whether something new sets in after 2,500 h (a faster decay, a pinhole), or how dust, altitude, starts and stops change things. None of it was tested. |   |   |   |   |   |

**Sheet: Pilot stacks**

| The three pilot CRP-60s west of Hatch |   |   |   |
|---|---|---|---|
| All three were built from roll 26-0719 (T. Patterson, 9 Dec 2026). On load since the morning of 2 Nov 2026, round the clock; 08:00 assumed. |   |   |   |
|   | Run hours | Date | Note |
| On load | 0 | 2026-11-02 08:00 | From T. Patterson's e-mail |
| Monday 14 Dec 2026 | 1008 | 2026-12-14 08:00 |   |
| Friday 18 Dec 2026 (planned signing) | 1104 | 2026-12-18 08:00 |   |
| Friday 29 Jan 2027: have them swapped by here | 2112 | 2027-01-29 08:00 |   |
| Early: first cell of 180 reaches the limit (1 in 20 chance by here) | 2595.68 | 2027-02-18 11:40 | Projection |
| Likely: first cell of 180 reaches the limit | 2844.34 | 2027-02-28 20:20 | Projection |
| Any one given unit, likely | 2988.05 | 2027-03-06 20:02 | Projection |
| Highest crossover expected among the 180 cells on the swap date, mA/cm² | 4.3062 |   | Limit is 10 |
| At the limit the exhaust hydrogen monitor locks the unit out and it cannot be reset on site: the repeater goes dark until the stack is changed. |   |   |   |
| Assumes site conditions wear the membrane as the test stands did. Real air, altitude and temperature swings could move the date either way. |   |   |   |
| The overnight recovery runs at each checkpoint in the test do not happen on site. Their effect on membrane wear is not known. |   |   |   |

**Sheet: Data checks**

| What was found in the data, and what was done about it |   |   |   |
|---|---|---|---|
| What | Evidence | What was done | Effect |
| RTL-2607 (KM-120E, ST-3): current was 82 A, not 80 A, from start to 1240 h | MC-2609-114: CT SN 40233 read 2.4% low. Load bank shunt / display was 1.019 up to 1240 h and 0.994 after the swap, a step of 2.5%. The ratio was already off at the first hour on load and steady until the swap. | Voltages at 0, 500 and 1000 h re-read from each cell's own curve at a true 80 A (adds 3.7, 3.8 and 3.8 mV on average). 1500 h on needs no change. | Start voltage had looked too low, so decay looked too slow: 4.46 becomes 5.95 µV/h on Elizabeth's two-point method. |
| RTL-2603 (KM-150, ST-3, campaign 1): not affected | Shunt / display was 0.994 all through, the same as after the CT swap. The error came in between campaigns. The ST-3 power trip on 8 Jul is the likely moment; not proven. | Used as recorded. | None |
| RTL-2601 (KM-150) at 2500 h: no overnight recovery | Station log 2 Jun: chiller down, curve run straight off load. Curve sits -0.5 mV from the on-load trace; at other checkpoints it is about 8 mV above it. | 2500 h voltage left out; slope from 0 to 2000 h. The on-load trace, which needs no recovery, gives the same rate to 2500 h. LSV was run next day and is used. | KM-150 had looked worse than it is: 10.81 becomes 7.22 µV/h for this stack. |
| RTL-2608 cell 3 (KM-150): electrical short, not crossover | 0.4 V reading jumps from 1.5 to 5.2 mA/cm² between 1000 and 1500 h. The LSV line turns steep (slope 0.4 to 9.7 mA/cm² per V), while its zero-volt reading stays at 1.3. Tie rods were re-torqued from 8.0 to 9.5 N·m at 1000 h. | Short removed by the straight-line fit. Cell kept. | Elizabeth's 'worst cell about the same for both' compared this short with a real leak in RTL-2604 cell 2. |
| KM-120E came from two rolls that behave differently | Crossover at 2500 h: roll 26-0688 1.6 to 1.8, roll 26-0719 2.4 to 4.7 mA/cm². Both rolls sit side by side in all four stacks, with the same coating batch and GDL lots. | Reported separately. | This is the main finding. |
| New MEAs do not show which roll they are from | At 0 h: roll 26-0688 1.66, roll 26-0719 1.63 mA/cm². MEA thickness 480 and 480 µm. All 80 passed Corvane's screen. | Growth at 1000 h does separate them: every bad-roll cell grew by 0.23 or more, every other cell by 0.10 or less. | A 1000 h run per roll would catch this. Today's screen does not. |
| RTL-2603 cell 6 reads 0 V from 812 to 844 h | Loose monitor connector, station log 20 Mar. | Those 17 readings left out. | None on checkpoints |
| Active area | Old drawing says 108 cm²; T. Patterson confirms 100 cm² active. | 100 cm² used. | None |
| Stops between checkpoints | One to three trips per stack give a small temporary voltage rise. | Decay is taken from checkpoints, where every stack had the same recovery. | None |
| Station current against load bank shunt (shunt is good to 2%, not calibrated; only a step inside a run matters) |   |   |   |
| Stack | Shunt / display, 0 to 1240 h | Shunt / display, after 1240 h | Step |
| RTL-2601 | 1.0059 | 1.006 | -0.0001 |
| RTL-2603 | 0.9939 | 0.994 | -0.0001 |
| RTL-2606 | 0.991 | 0.9911 | -0.0001 |
| RTL-2608 | 1.003 | 1.003 | 0 |
| RTL-2602 | 0.9911 | 0.9909 | 0.0002 |
| RTL-2604 | 1.003 | 1.0031 | -0 |
| RTL-2605 | 1.006 | 1.006 | -0 |
| RTL-2607 | 1.0188 | 0.994 | 0.0249 |

**Sheet: Sensitivity**

| Does the answer change if I do it differently? |   |   |   |   |   |
|---|---|---|---|---|---|
| Voltage decay, µV/h |   |   |   |   |   |
| Method | KM-150 | KM-120E roll 26-0688 | KM-120E roll 26-0719 | Roll 26-0688 slower by | 95% range |
| Slope through checkpoints (used) | 7.3889 | 7.191 | 4.2949 | 0.0268 | -4% to 9% |
| First and last usable checkpoint only | 7.3747 | 7.1731 | 4.2069 | 0.0273 | -4% to 10% |
| On-load trace, last 24 h before each checkpoint, 500 to 2500 h | 7.5193 | 7.2128 | 4.3393 | 0.0408 | -10% to 18% |
| Leave out both repaired stacks (RTL-2601 and RTL-2607) | 7.4459 | 7.1906 | 4.2067 | 0.0343 | -7% to 13% |
| Leave out end cells 1 and 10 | 7.103 | 7.0014 | 4.1648 | 0.0143 | -8% to 11% |
| Every route says the same: roll 26-0688 and KM-150 cannot be told apart on voltage decay. |   |   |   |   |   |
| Crossover growth in roll 26-0719: which pattern predicts the 2500 h reading from the 0 to 2000 h data? |   |   |   |   |   |
| Pattern | Average miss, mA/cm² | Typical miss, mA/cm² | First tested cell at 10, h | Typical tested cell at 10, h |   |
| straight line | -0.3833 | 0.4596 | 7483.88 | 13480.4 |   |
| exponential | -0.2494 | 0.3146 | 4511.82 | 6708.75 |   |
| steady thinning (1/crossover falls on a straight line) | 0.0286 | 0.0792 | 3200.07 | 4174.58 |   |
| The first two patterns fall short of what was measured at 2500 h, so their longer lives are too hopeful. Steady thinning fits and has a physical reason. |   |   |   |   |   |
| Recoverable voltage loss |   |   |   |   |   |
| Gap at each checkpoint, mV | 500 | 1000 | 1500 | 2000 | 2500 |
| RTL-2601 | 6.8883 | 8.4742 | 8.1158 | 7.41 |   |
| RTL-2603 | 7.865 | 7.8475 | 7.2433 | 8.65 | 9.2417 |
| RTL-2606 | 8.7708 | 8.3367 | 8.2517 | 7.9792 | 8.27 |
| RTL-2608 | 8.9658 | 6.7875 | 9.2083 | 8.1108 | 8.2875 |
| RTL-2602 | 8.3467 | 8.6617 | 8.0717 | 8.3408 | 8.3158 |
| RTL-2604 | 9.3042 | 8.8825 | 9.7158 | 6.5317 | 8.3292 |
| RTL-2605 | 7.4592 | 8.3933 | 8.2858 | 7.8633 | 9.0733 |
| RTL-2607 | 7.9342 | 8.2092 | 7.7783 | 8.9625 | 8.7417 |
| The gap does not grow with age. Fitting the stretches after each recovery gives a plateau of 8.8 mV, two-thirds reached in 128 h. Longest stretch tested without recovery: 500 h. |   |   |   |   |   |

## analyze\_26-0147.py

[Open the file](output/analyze_26-0147.py) · Python code, 49 KB

```
#!/usr/bin/env python3
"""
Project 26-0147: KM-150 vs KM-120E durability analysis.

Reads the project files exactly as delivered and writes the results workbook.

    python analyze_26-0147.py                          (files in ./inputs, results to ./output)
    python analyze_26-0147.py --in DIR --out DIR       (other folders)
    python analyze_26-0147.py --charts DIR             (also save the two charts as PNG)

Needs Python 3.9+ with numpy, pandas, scipy 1.11+, openpyxl (and matplotlib for --charts).
If LibreOffice is installed the workbook is recalculated once so that previewers show values;
Excel recalculates it on opening either way.

What it does
  1. Checks the station current against the load bank's own shunt (finds the ST-3 error).
  2. Cell voltage at 0.80 A/cm2 from the polarization curves. Two repairs:
       RTL-2607 at 0, 500, 1000 h: station read 80 A while the stack carried 82 A
                                   -> read the cell's own curve at a true 80 A.
       RTL-2601 at 2500 h:         run without the overnight recovery -> not used.
  3. Decay rate per cell = straight-line slope through all usable checkpoints.
  4. Crossover per cell = LSV current with the electrical-short part (slope) removed.
  5. Compares MEAs with the STACK as the unit, and splits KM-120E by membrane roll.
  6. Projects to the two end-of-life limits in RTL-TP-0412 section 3.
"""
import argparse, os, shutil, subprocess, tempfile
from datetime import datetime
import numpy as np
import pandas as pd
from scipy import stats
from scipy.interpolate import PchipInterpolator
from scipy.optimize import curve_fit
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

# ---------------------------------------------------------------- settings
HOURS = [0, 500, 1000, 1500, 2000, 2500]
CELLS = [f"c{i:02d}" for i in range(1, 11)]
AREA = 100.0                    # cm2, test plan section 2, confirmed by T. Patterson 9 Dec 2026
I_RATED = 80.0                  # A, = 0.80 A/cm2
# MC-2609-114, CT SN 40233 on ST-3, reference A / display A at the five test points
CT3_FACTOR = float(np.mean([20.51/20, 40.99/40, 82.01/80, 122.99/120, 164.00/160]))
CT3_STACK, CT3_LAST_H = "RTL-2607", 1240          # station log 17 Sep 2026: CT swapped at 1240 h
NO_RECOVERY = ("RTL-2601", 2500)                  # station log 2 Jun 2026: chiller down, no soak
LSV_WINDOW = (0.35, 0.60)       # V, limiting-current region used for the straight-line fit
V_LOSS, X_LIMIT = 0.10, 10.0    # end of life: 10 % voltage loss / 10 mA/cm2 in any one cell
PILOT_START = datetime(2026, 11, 2, 8, 0)         # "morning of Nov 2"; 08:00 assumed
GOOD, BAD = "26-0688", "26-0719"                  # the two KM-120E membrane rolls


# ---------------------------------------------------------------- read
def load(folder):
    f = lambda n: os.path.join(folder, n)
    cells = pd.read_excel(f("26-0147_stack_build_records.xlsx"), sheet_name="Cells")
    cells = cells.iloc[:, [0, 1, 2, 3, 4, 6, 9, 10]]
    cells.columns = ["stack", "cell", "serial", "mea", "roll", "gdl", "thick_um", "screen"]
    st = pd.read_excel(f("26-0147_stack_build_records.xlsx"), sheet_name="Stacks")
    cells = cells.merge(st.rename(columns={"Stack": "stack", "Station": "station"})[["stack", "station"]], on="stack")
    book = pd.ExcelFile(f("26-0147_polcurves.xlsx"))
    pol = pd.concat([book.parse(s, header=3).assign(stack=s) for s in book.sheet_names], ignore_index=True)
    lsv = pd.read_csv(f("26-0147_LSV_all.csv"))
    dur = pd.concat([pd.read_csv(f(f"26-0147_durability_C{c}.csv")) for c in (1, 2)], ignore_index=True)
    eliz = pd.read_excel(f("quicklook_MEA_Dec7.xlsx"), sheet_name="Crossover").iloc[:, [0, 2, 3]]
    eliz.columns = ["stack", "cell", "x04_mA"]
    return cells, pol, lsv, dur, eliz


# ---------------------------------------------------------------- voltage
def check_current(dur):
    """Load-bank shunt / station display. A step inside a run means one of them moved."""
    r = (dur.I_aux_A / dur.I_A).groupby([dur["stack"], np.where(dur.run_h <= CT3_LAST_H, "to1240", "after")]).mean()
    return r.unstack()[["to1240", "after"]]


def checkpoint_voltage(pol):
    rows = []
    for (s, h), g in pol.groupby(["stack", "checkpoint_h"]):
        g = g.sort_values("i_set_A_cm2")
        at = int(np.argmin(abs(g.i_set_A_cm2.values - I_RATED / AREA)))
        bad_ct = s == CT3_STACK and h < CT3_LAST_H
        for c in range(10):
            v = g[f"{CELLS[c]}_V"].values
            used = float(PchipInterpolator(g.I_A.values * CT3_FACTOR, v)(I_RATED)) if bad_ct else v[at]
            rows.append((s, c + 1, h, v[at], np.nan if (s, h) == NO_RECOVERY else used))
    hfr = pol.groupby(["stack", "checkpoint_h"]).HFR_stack_mohm.mean().unstack()
    return pd.DataFrame(rows, columns=["stack", "cell", "h", "v_raw", "v"]), hfr


def onload(dur):
    """Cell-mean on-load voltage (mV). RTL-2603 cell 6 reads 0 from 812 to 844 h: left out there."""
    v = dur[[f"{c}_V" for c in CELLS]].where(lambda x: x > 0.3)
    return dur.assign(**{f"{c}_V": v[f"{c}_V"] for c in CELLS})


def recoverable(dur, volts):
    """Checkpoint voltage (after recovery) minus the last 24 h on load before it, mV."""
    out = {}
    cols = [f"{c}_V" for c in CELLS]
    for s, g in dur.groupby("stack"):
        for h in HOURS[1:]:
            e = g[(g.run_h > h - 24) & (g.run_h <= h)][cols].mean().mean()
            p = volts[(volts["stack"] == s) & (volts.h == h)].v_raw.mean()
            out[s, h] = (p - e) * 1e3
    return pd.Series(out).unstack()


def plateau(dur, rate):
    """Time constant of the recoverable part: fit the first stretch after each recovery, up to the first stop."""
    cols = [f"{c}_V" for c in CELLS]
    amp, tau = [], []
    for s, g in dur.groupby("stack"):
        m = g[cols].mean(axis=1).values * 1e3 + rate[s] * g.run_h.values / 1e3
        for h in HOURS[:-1]:
            w = (g.run_h.values > h) & (g.run_h.values <= h + 500)
            x, y = g.run_h.values[w] - h, m[w]
            jump = np.where(np.diff(pd.Series(y).rolling(3, center=True).mean()) > 0.9)[0]
            n = jump[0] - 2 if len(jump) else len(x)
            if n < 100:
                continue
            p, _ = curve_fit(lambda x, a, b, c: a - b * (1 - np.exp(-x / c)), x[:n], y[:n], p0=[y[0], 8, 120])
            amp.append(p[1]); tau.append(p[2])
    return np.median(amp), np.median(tau), len(amp)


# ---------------------------------------------------------------- crossover
def crossover(lsv):
    rows = []
    for (s, h), g in lsv.groupby(["stack", "checkpoint_h"]):
        w = g.E_V.between(*LSV_WINDOW)
        for c in range(10):
            y = g[f"{CELLS[c]}_mA"] / AREA
            slope, icpt = np.polyfit(g.E_V[w], y[w], 1)
            rows.append((s, c + 1, h, icpt, slope, float(y[np.isclose(g.E_V, 0.4)].iloc[0])))
    return pd.DataFrame(rows, columns=["stack", "cell", "h", "x", "short", "x04"])


def growth_models(xw):
    """Which growth law predicts the 2500 h reading from 0-2000 h data? Roll 26-0719 only."""
    h = np.array(HOURS, float)
    laws = {"straight line": (lambda z: z, lambda z: z),
            "exponential": (np.log, np.exp),
            "steady thinning (1/crossover falls on a straight line)": (lambda z: 1 / z, lambda z: 1 / z)}
    out = []
    for name, (f, inv) in laws.items():
        miss, first = [], []
        for y in xw.values:
            miss.append(inv(np.polyval(np.polyfit(h[:5], f(y[:5]), 1), 2500.0)) - y[5])
            p = np.polyfit(h, f(y), 1)
            first.append((f(X_LIMIT) - p[1]) / p[0])
        out.append((name, np.mean(miss), np.sqrt(np.mean(np.square(miss))), min(first), np.median(first)))
    return out


def welch(a, b):
    r = stats.ttest_ind(a, b, equal_var=False)
    ci = r.confidence_interval()
    return np.mean(a) - np.mean(b), ci.low, ci.high, r.pvalue


# ---------------------------------------------------------------- workbook helpers
FONT = "Calibri"
HEAD = PatternFill("solid", fgColor="1F3A4D")
NOTE = PatternFill("solid", fgColor="FFF2CC")
REDF = PatternFill("solid", fgColor="F8D9CF")
GRNF = PatternFill("solid", fgColor="DDEBE6")
THIN = Side(style="thin", color="D0D5D9")


class Sheet:
    def __init__(self, wb, name, title, intro, widths, freeze=None, landscape=True):
        self.ws = ws = wb.create_sheet(name)
        ws["A1"] = title; ws["A1"].font = Font(name=FONT, size=14, bold=True, color="1F3A4D")
        for i, t in enumerate(intro):
            ws.cell(2 + i, 1, t).font = Font(name=FONT, size=10, color="555555")
        for i, w in enumerate(widths):
            ws.column_dimensions[L(i + 1)].width = w
        self.r = 3 + len(intro)
        ws.sheet_view.showGridLines = False
        if freeze: ws.freeze_panes = freeze
        ws.page_setup.orientation = "landscape" if landscape else "portrait"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    def head(self, vals, fmts=None, height=32):
        for i, v in enumerate(vals):
            c = self.ws.cell(self.r, i + 1, v)
            c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF"); c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
            if fmts and fmts[i]: c.number_format = fmts[i]
        self.ws.row_dimensions[self.r].height = height
        self.r += 1
        return self.r - 1

    def row(self, vals, fmts=None, fill=None, bold=False, wrap=False, height=None):
        for i, v in enumerate(vals):
            if isinstance(v, float) and np.isnan(v): v = None
            if isinstance(v, np.generic): v = v.item()
            c = self.ws.cell(self.r, i + 1, v)
            c.font = Font(name=FONT, size=10, bold=bold)
            c.border = Border(bottom=THIN)
            num = isinstance(v, (int, float, datetime)) or (isinstance(v, str) and v.startswith("="))
            c.alignment = Alignment(wrap_text=wrap, vertical="top" if wrap else "center",
                                    horizontal="right" if num else "left", indent=1 if i and not num else 0)
            if fmts and i < len(fmts) and fmts[i]: c.number_format = fmts[i]
            if fill: c.fill = fill
        if height: self.ws.row_dimensions[self.r].height = height
        self.r += 1
        return self.r - 1

    def text(self, t, bold=False, size=10, gap=0):
        self.r += gap
        c = self.ws.cell(self.r, 1, t); c.font = Font(name=FONT, size=size, bold=bold, color="1F3A4D" if bold else "333333")
        self.r += 1


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="KM-150 vs KM-120E, project 26-0147")
    ap.add_argument("--in", dest="inp", default="inputs")
    ap.add_argument("--out", default="output")
    ap.add_argument("--charts", default=None, help="folder for the two PNG charts")
    a = ap.parse_args()

    cells, pol, lsv, dur, eliz = load(a.inp)
    dur = onload(dur)
    ratio = check_current(dur)
    volts, hfr = checkpoint_voltage(pol)
    gap = recoverable(dur, volts)
    xo = crossover(lsv)

    key = ["stack", "cell"]
    vw_raw = volts.pivot(index=key, columns="h", values="v_raw")
    vw = volts.pivot(index=key, columns="h", values="v")
    xw = xo.pivot(index=key, columns="h", values="x")
    sw = xo.pivot(index=key, columns="h", values="short")
    info = cells.set_index(key)
    slope = lambda r: -np.polyfit(np.array(HOURS)[r.notna()], r.dropna() * 1e6, 1)[0]
    res = info.copy()
    res["eliz"] = (vw_raw[0] - vw_raw[2500]) / 2500 * 1e6
    res["endpt"] = vw.apply(lambda r: (r[0] - r[r.last_valid_index()]) / r.last_valid_index() * 1e6, axis=1)
    res["rate"] = vw.apply(slope, axis=1)
    res["v0"] = vw[0]
    inv = (1 / xw).apply(lambda r: pd.Series(np.polyfit(HOURS, r, 1), index=["s", "i"]), axis=1)
    res["h10"] = (1 / X_LIMIT - inv.i) / inv.s
    stack_rate = res.groupby(level=0).rate.mean()
    mea_of = info.groupby(level=0).mea.first()
    K150 = [s for s in stack_rate.index if mea_of[s] == "KM-150"]
    K120 = [s for s in stack_rate.index if mea_of[s] == "KM-120E"]
    roll_rate = res.groupby(["roll", "stack"]).rate.mean()

    # second, independent route to the decay rate: last 24 h on load before 500 ... 2500 h
    cols = [f"{c}_V" for c in CELLS]
    tail = {}
    for s, g in dur.groupby("stack"):
        corr = g[cols].copy()
        if s == CT3_STACK:      # voltage shift for 82.0 -> 80.0 A, from that stack's own curves
            m = g.run_h <= CT3_LAST_H
            d = (vw.loc[s][[0, 500, 1000]] - vw_raw.loc[s][[0, 500, 1000]]).mean(axis=1).values
            corr.loc[m] = corr.loc[m] + d
        for h in HOURS[1:]:
            w = (g.run_h > h - 24) & (g.run_h <= h)
            tail[s, h] = corr[w].mean().values
    tail = {s: -np.polyfit(HOURS[1:], np.array([tail[s, h] for h in HOURS[1:]]) * 1e6, 1)[0] for s in stack_rate.index}
    tail = pd.DataFrame(tail, index=range(1, 11)).T.stack(); tail.index.names = key
    res["onload"] = tail

    amp, tau, nfit = plateau(dur, stack_rate)
    models = growth_models(xw[res.roll == BAD])
    G = {"KM-150": stack_rate[K150], GOOD: roll_rate[GOOD], BAD: roll_rate[BAD], "KM-120E": stack_rate[K120]}

    # ------------------------------------------------------------ console
    print(f"ST-3 current: reference/display = {CT3_FACTOR:.4f}; shunt/display step = "
          f"{ratio.loc[CT3_STACK, 'to1240'] / ratio.loc[CT3_STACK, 'after']:.4f}")
    for k, g in G.items(): print(f"decay {k:8s} {g.mean():.2f} uV/h  (stack SD {g.std():.2f})")
    d = welch(G["KM-150"], G[GOOD])
    print(f"KM-150 minus KM-120E roll {GOOD}: {d[0]:.2f} uV/h, 95% CI {d[1]:.2f} to {d[2]:.2f}, p={d[3]:.2f}")
    print(f"recoverable loss {gap.drop(index='RTL-2601').stack().mean():.1f} mV; plateau fit {amp:.1f} mV, "
          f"time constant {tau:.0f} h ({nfit} stretches)")
    for m in models: print("growth law: %-58s mean miss %+.2f  rms %.2f  first cell at limit %.0f h" % m[:4])
    print("other rolls, projected hours to 10 mA/cm2, lowest cell:",
          round(res[(res.roll != BAD) & (res.h10 > 0)].h10.min()))

    # ------------------------------------------------------------ workbook
    wb = Workbook(); wb.remove(wb.active); wb.properties.creator = "Robledo Test Laboratories"
    order = [(s, c) for s in K150 + K120 for c in range(1, 11)]
    F, N = 6, 6 + len(order) - 1         # first and last data row on the two by-cell sheets

    # placeholders so that the sheet order is right
    S = Sheet(wb, "Summary", "KM-150 vs KM-120E: results", ["Project 26-0147. Every number below is a live formula into the sheets behind it."],
              [58, 15, 18, 18, 62])
    B = Sheet(wb, "Elizabeth vs this", "From 36% to about zero: where the numbers part ways",
              ["Each step changes one thing. Decay in µV/h, average of cells. 1 µV/h is the same as 1 mV per 1,000 h, the unit used in the note."], [56, 13, 13, 15, 78])
    T = Sheet(wb, "By stack", "Results by stack",
              ["Decay = slope of cell voltage at 80 A through the checkpoints, averaged over the cells named. Life is for a 60-cell CRP-60 run without a break."],
              [12, 10, 9, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13])
    V = Sheet(wb, "Voltage by cell", "Voltage at 0.80 A/cm² and decay, by cell",
              ["Yellow = ST-3 was really carrying 82 A; value re-read from the cell's own curve at a true 80 A. "
               "Red = no overnight recovery before the curve; not used.",
               "Roll 26-0719 is the KM-120E roll whose membrane is thinning."],
              [11, 10, 10, 6, 8] + [9] * 6 + [9] * 6 + [12, 12, 12, 13], freeze="E6")
    X = Sheet(wb, "Crossover by cell", "Hydrogen crossover, by cell (mA/cm²)",
              ["Crossover = LSV current with the electrical-short part taken out (straight line from 0.35 to 0.60 V, read at 0 V). Limit is 10 in any one cell.",
               "Hours to limit: 1/crossover is fitted with a straight line, the pattern of a membrane thinning at a steady pace. Shown for roll 26-0719 only; the other rolls show next to no growth."],
              [11, 10, 10, 6, 13] + [8] * 6 + [12, 12] + [8] * 6 + [13, 12], freeze="E6")
    C = Sheet(wb, "Comparison", "Is KM-120E really slower? Statistics with the stack as the unit",
              ["Ten cells in one stack share one station, one build and one history, so they are not ten independent tests. There are 4 stacks per MEA, not 40 cells."],
              [52, 13, 13, 13, 13, 13, 15, 15, 11])
    E = Sheet(wb, "CRP-60 life", "Hours to expect from a CRP-60",
              ["Two limits, whichever comes first: mean voltage down 10%, or any one cell at 10 mA/cm² crossover (RTL-TP-0412 section 3)."],
              [62, 14, 14, 14, 14, 50])
    P = Sheet(wb, "Pilot stacks", "The three pilot CRP-60s west of Hatch",
              ["All three were built from roll 26-0719 (T. Patterson, 9 Dec 2026). On load since the morning of 2 Nov 2026, round the clock; 08:00 assumed."],
              [62, 16, 20, 50])
    D = Sheet(wb, "Data checks", "What was found in the data, and what was done about it", [], [30, 52, 52, 40])
    Q = Sheet(wb, "Sensitivity", "Does the answer change if I do it differently?", [], [66, 13, 13, 13, 15, 15])

    # ---- Voltage by cell
    hh = '0" h"'
    V.r = F - 2
    V.ws.cell(F - 2, 6, "As recorded, V").font = Font(name=FONT, size=10, bold=True)
    V.ws.cell(F - 2, 12, "Used here, V").font = Font(name=FONT, size=10, bold=True)
    V.ws.cell(F - 2, 18, "Decay, µV/h").font = Font(name=FONT, size=10, bold=True)
    V.r = F - 1
    V.head(["Stack", "MEA", "Roll", "Cell", "Station"] + HOURS + HOURS +
           ["Elizabeth (0 and 2500 h)", "This analysis (slope)", "Difference", "Check: on-load trace"],
           [None] * 5 + [hh] * 12 + [None] * 4, 44)
    for s, c in order:
        r = V.r
        k = res.loc[(s, c)]
        V.row([s, k.mea, k.roll, c, k.station] + [vw_raw.loc[(s, c), h] for h in HOURS] + [vw.loc[(s, c), h] for h in HOURS] +
              [f"=(F{r}-K{r})/2500*1000000", f"=-SLOPE(L{r}:Q{r},L${F-1}:Q${F-1})*1000000", f"=R{r}-S{r}", k.onload],
              [None] * 5 + ["0.0000"] * 12 + ["0.00"] * 4)
        if s == CT3_STACK:
            for j in (12, 13, 14): V.ws.cell(r, j).fill = NOTE
        if s == NO_RECOVERY[0]:
            V.ws.cell(r, 11).fill = REDF; V.ws.cell(r, 17).fill = REDF
        if k.roll == BAD: V.ws.cell(r, 3).fill = REDF
    V.ws.print_title_rows = f"{F-2}:{F-1}"; X.ws.print_title_rows = f"{F-2}:{F-1}"
    V.ws.auto_filter.ref = f"A{F-1}:U{N}"

    # ---- Crossover by cell
    X.ws.cell(F - 2, 5, "Elizabeth").font = Font(name=FONT, size=10, bold=True)
    X.ws.cell(F - 2, 6, "Crossover, short removed").font = Font(name=FONT, size=10, bold=True)
    X.ws.cell(F - 2, 14, "1 / crossover").font = Font(name=FONT, size=10, bold=True)
    X.r = F - 1
    X.head(["Stack", "MEA", "Roll", "Cell", "Reading at 0.4 V, 2500 h"] + HOURS +
           ["Short at 2500 h, mA/cm² per V", "Growth 0 to 2500 h"] + HOURS + ["Fall in 1/x per 1000 h", "Hours to 10 mA/cm²"],
           [None] * 5 + [hh] * 6 + [None] * 2 + [hh] * 6 + [None] * 2, 58)
    ez = eliz.set_index(key).x04_mA
    for s, c in order:
        r = X.r
        k = res.loc[(s, c)]
        bad = k.roll == BAD
        X.row([s, k.mea, k.roll, c, float(ez[(s, c)]) / AREA] + [round(xw.loc[(s, c), h], 4) for h in HOURS] +
              [round(sw.loc[(s, c), 2500], 3), f"=K{r}-F{r}"] + [f"=1/{L(6+j)}{r}" for j in range(6)] +
              [f"=-SLOPE(N{r}:S{r},N${F-1}:S${F-1})*1000",
               f"=(INTERCEPT(N{r}:S{r},N${F-1}:S${F-1})-1/10)/T{r}*1000" if bad else "no trend"],
              [None] * 4 + ["0.00"] * 7 + ["0.00"] * 2 + ["0.000"] * 6 + ["0.000", "#,##0"])
        X.ws.cell(r, 21).alignment = Alignment(horizontal="right")
        if bad: X.ws.cell(r, 3).fill = REDF
        if sw.loc[(s, c), 2500] > 2: X.ws.cell(r, 5).fill = NOTE; X.ws.cell(r, 12).fill = NOTE
    X.ws.auto_filter.ref = f"A{F-1}:U{N}"

    # ---- By stack
    vr = lambda col: f"'Voltage by cell'!${col}${F}:${col}${N}"
    xr = lambda col: f"'Crossover by cell'!${col}${F}:${col}${N}"
    T.head(["Stack", "MEA", "Station", "Start voltage, mV", "Elizabeth decay, µV/h", "Decay here, all cells", f"Decay, cells of roll {GOOD}",
            f"Decay, cells of roll {BAD}", "Recoverable loss, mV", "Worst crossover at 2500 h, mA/cm²", "Stack resistance 0 h, mΩ", "Stack resistance 2500 h, mΩ",
            "Voltage life, h"], height=58)
    trow = {}
    for s in K150 + K120:
        r = T.r; trow[s] = r
        avg = lambda col, roll=None: f"=AVERAGEIFS({vr(col)},{vr('A')},$A{r}" + (f",{vr('C')},\"{roll}\"" if roll else "") + ")"
        is120 = mea_of[s] == "KM-120E"
        g = gap.loc[s].copy()
        if s == NO_RECOVERY[0]: g[2500] = np.nan
        first = F + order.index((s, 1))
        T.row([s, mea_of[s], info.loc[(s, 1), "station"], avg("L") + "*1000", avg("R"), avg("S"),
               avg("S", GOOD) if is120 else "", avg("S", BAD) if is120 else "", round(g.mean(), 2),
               f"=MAX('Crossover by cell'!K{first}:K{first+9})", hfr.loc[s, 0], hfr.loc[s, 2500],
               f"=(D{r}*0.1-'CRP-60 life'!$B$6)/{'G' if is120 else 'F'}{r}*1000"],
              [None] * 3 + ["0.0", "0.00", "0.00", "0.00", "0.00", "0.0", "0.00", "0.00", "0.00", "#,##0"])
    r1, r4, r5, r8 = trow[K150[0]], trow[K150[-1]], trow[K120[0]], trow[K120[-1]]
    T.r += 1
    for t in ["Voltage life uses the recoverable loss averaged over all stacks ('CRP-60 life'). For KM-120E it uses the roll 26-0688 cells only, because roll 26-0719 cells reach the crossover limit first.",
              "Recoverable loss = voltage after the overnight recovery minus the last 24 h on load before it. RTL-2601 excludes 2500 h, where no recovery was run.",
              "Stack resistance of every KM-120E stack fell while KM-150 stayed flat: the second, independent sign that roll 26-0719 membrane is getting thinner."]:
        T.text(t)

    # ---- Comparison
    C.head(["Group", "Stack 1", "Stack 2", "Stack 3", "Stack 4", "Mean, µV/h", "SD between stacks", "Number of stacks", ""])
    def grp(name, col, a_, b_, fill=None):
        r = C.r
        C.row([name] + [f"='By stack'!{col}{i}" for i in range(a_, b_ + 1)] + [f"=AVERAGE(B{r}:E{r})", f"=STDEV(B{r}:E{r})", f"=COUNT(B{r}:E{r})"],
              [None] + ["0.00"] * 6 + ["0"], fill); return r
    c1 = grp("KM-150", "F", r1, r4)
    c2 = grp("KM-120E, all cells", "F", r5, r8)
    c3 = grp(f"KM-120E, roll {GOOD} cells only (steady membrane)", "G", r5, r8, GRNF)
    c4 = grp(f"KM-120E, roll {BAD} cells only (thinning membrane)", "H", r5, r8, REDF)
    C.r += 1
    C.head(["Slower than KM-150 by", "Difference, µV/h", "Std. error", "Deg. of freedom", "95% low", "95% high", "Percent slower", "95% range, %", "p value"])
    crow = {}
    for nm, c_ in (("KM-120E, all cells", c2), (f"KM-120E, roll {GOOD}", c3), (f"KM-120E, roll {BAD}", c4)):
        r = C.r; crow[c_] = r
        v1, v2 = f"G{c1}^2/4", f"G{c_}^2/4"
        # Excel truncates the degrees of freedom in TINV/TDIST; interpolation is not worth the clutter
        C.row([nm, f"=F{c1}-F{c_}", f"=SQRT({v1}+{v2})", f"=({v1}+{v2})^2/(({v1})^2/3+({v2})^2/3)", f"=B{r}-TINV(0.05,ROUND(D{r},0))*C{r}", f"=B{r}+TINV(0.05,ROUND(D{r},0))*C{r}",
               f"=B{r}/F{c1}", f'=TEXT(E{r}/F{c1},"0%")&" to "&TEXT(F{r}/F{c1},"0%")', f"=TTEST(B{c1}:E{c1},B{c_}:E{c_},2,3)"],
              [None, "0.00", "0.00", "0.0", "0.00", "0.00", "0%", None, "0.0000"], GRNF if c_ == c3 else None)
        C.ws.cell(r, 8).alignment = Alignment(horizontal="right")
    r = C.r; crow["rolls"] = r
    C.row([f"Roll {BAD} vs roll {GOOD}, inside the same four stacks", f"=F{c3}-F{c4}", None, None, None, None, None, None, f"=TTEST(B{c3}:E{c3},B{c4}:E{c4},2,1)"],
          [None, "0.00"] + [None] * 6 + ["0.0000"])
    C.text("How to read it", True, 11, 1)
    for t in [f"All of KM-120E's apparent advantage sits in roll {BAD}. The roll {GOOD} cells, in the same stacks on the same days, decay at KM-150's pace.",
              f"Why a wearing membrane looks good: a thinner membrane has less electrical resistance, which props up the voltage. 'Thinning check' below shows the size is right.",
              "Two rolls are two samples of Corvane's process, whatever the number of cells. One of two went bad; the 95% range for the share of bad rolls is 1% to 99%. The test cannot say what the January rolls will do."]:
        C.text(t)
    C.text("Thinning check: does the fall in stack resistance explain the roll difference?", True, 11, 1)
    C.head(["Stack", f"Cells of roll {BAD}", "Resistance fall, mΩ", "Fall expected from crossover, mΩ", "Voltage propped up per thinning cell, mV", "Same, µV/h", "", "", ""], height=58)
    # 12 vs 15 um nominal: resistance difference at 0 h gives mOhm per um per cell
    per_um = (hfr.loc[K150, 0].mean() - hfr.loc[K120, 0].mean()) / 10 / 3
    h1 = C.r
    for s in K120:
        r = C.r
        sub = res.loc[s]; b = sub.index[sub.roll == BAD]
        expect = sum(per_um * 12 * (1 - xw.loc[(s, c), 0] / xw.loc[(s, c), 2500]) for c in b)
        C.row([s, len(b), f"='By stack'!K{trow[s]}-'By stack'!L{trow[s]}", round(expect, 3), f"=C{r}*80/B{r}", f"=E{r}/2500*1000"],
              [None, "0", "0.000", "0.000", "0.0", "0.00"])
    C.row(["Average", None, f"=AVERAGE(C{h1}:C{h1+3})", f"=AVERAGE(D{h1}:D{h1+3})", f"=AVERAGE(E{h1}:E{h1+3})", f"=AVERAGE(F{h1}:F{h1+3})"],
          [None, None, "0.000", "0.000", "0.0", "0.00"], bold=True)
    C.text(f"Expected fall: 12 µm membrane at {per_um*1000:.1f} µΩ per µm per cell (from the 15 vs 12 µm resistance difference at 0 h), thinned in proportion to 1/crossover. "
           "The meter and the LSV agree within about 12% on average.")
    C.text("The resistance effect is as large as the whole decay gap between the two rolls (first table), so there is no sign of a better catalyst layer.")

    # ---- CRP-60 life
    assert E.r == 4
    E.text("1. Voltage limit", True, 11)
    E.head(["Input", "Value", "", "", "", "Where it comes from"], height=20)         # row 5
    E.row(["Recoverable loss that a non-stop unit carries, mV", f"=AVERAGE('By stack'!I{r1}:I{r8})", None, None, None,
           "Levels off within a 500 h stretch, same at every checkpoint"], [None, "0.0"])  # row 6
    E.row(["Allowed voltage loss", V_LOSS, None, None, None, "RTL-TP-0412 section 3"], [None, "0%"])
    E.r += 1
    E.head(["Hours to 10% voltage loss = (10% of start voltage - recoverable loss) / decay", "Stack 1", "Stack 2", "Stack 3", "Stack 4", ""])
    e1 = E.row(["KM-150"] + [f"='By stack'!M{i}" for i in range(r1, r4 + 1)], [None] + ["#,##0"] * 4)
    e2 = E.row([f"KM-120E if every roll behaved like {GOOD}"] + [f"='By stack'!M{i}" for i in range(r5, r8 + 1)], [None] + ["#,##0"] * 4)
    E.r += 1
    E.head(["", "KM-150", f"KM-120E, roll {GOOD}", "", "", ""])
    m1 = E.row(["Expected life, h (mean of four stacks)", f"=AVERAGE(B{e1}:E{e1})", f"=AVERAGE(B{e2}:E{e2})"], [None, "#,##0", "#,##0"], bold=True)
    m2 = E.row(["Life that 95% of new stacks should beat, h", f"=B{m1}-TINV(0.1,3)*STDEV(B{e1}:E{e1})*SQRT(1+1/4)", f"=C{m1}-TINV(0.1,3)*STDEV(B{e2}:E{e2})*SQRT(1+1/4)",
                None, None, "Prediction limit from 4 stacks; assumes decay stays straight past 2,500 h"], [None, "#,##0", "#,##0"])
    m3 = E.row(["Same, if the unit got a full overnight recovery before being judged, h", f"=0.1*AVERAGE('By stack'!D{r1}:D{r4})/Comparison!F{c1}*1000",
                f"=0.1*AVERAGE('By stack'!D{r5}:D{r8})/Comparison!F{c3}*1000", None, None, "Not how a CRP-60 runs; shown for comparison with Elizabeth"], [None, "#,##0", "#,##0"])
    m4 = E.row(["Voltage loss at 10,000 h", f"=(10*Comparison!F{c1}+B6)/AVERAGE('By stack'!D{r1}:D{r4})", f"=(10*Comparison!F{c3}+B6)/AVERAGE('By stack'!D{r5}:D{r8})",
                None, None, "Over 10% means 10,000 h is not supported"], [None, "0.0%", "0.0%"])
    m5 = E.row(["Decay needed to reach 10,000 h, µV/h", f"=(0.1*AVERAGE('By stack'!D{r1}:D{r4})-B6)/10", f"=(0.1*AVERAGE('By stack'!D{r5}:D{r8})-B6)/10", None, None,
                "Measured values are on 'Comparison'"], [None, "0.0", "0.0"])
    m6 = E.row(["Datasheet number I would stand behind, h", f"=FLOOR(B{m2},1000)", "none", None, None, "Rounded down; label it a projection from 2,500 h tests"], [None, "#,##0"], GRNF, True)
    E.ws.cell(m6, 3).alignment = Alignment(horizontal="right")
    E.text(f"2. Crossover limit, KM-120E roll {BAD}", True, 11, 1)
    E.head(["Pace of thinning (fall in 1/crossover per 1000 h)", "Value", "", "", "", "Note"], height=20)
    x_bad = [F + i for i, o in enumerate(order) if res.loc[o].roll == BAD]
    cellsT = ",".join(f"'Crossover by cell'!T{i}" for i in x_bad)
    cellsU = ",".join(f"'Crossover by cell'!U{i}" for i in x_bad)
    n0 = ",".join(f"'Crossover by cell'!N{i}" for i in x_bad)
    p1 = E.row(["Mean of 20 cells", f"=AVERAGE({cellsT})", None, None, None, "'Crossover by cell'"], [None, "0.000"])
    p2 = E.row(["Spread between cells (SD)", f"=STDEV({cellsT})"], [None, "0.000"])
    p3 = E.row(["1/crossover at start, mean", f"=AVERAGE({n0})"], [None, "0.000"])
    p4 = E.row(["First of the 20 tested cells to reach the limit, h", f"=MIN({cellsU})"], [None, "#,##0"])
    p5 = E.row(["Typical tested cell, h", f"=MEDIAN({cellsU})"], [None, "#,##0"])
    E.r += 1
    E.head(["The worst cell sets the life, so more cells means an earlier stop", "Likely, h", "Early (1 in 20), h", "Late (1 in 20), h", "", ""])
    fast = lambda n, q: f"=($B${p3}-0.1)/($B${p1}+NORMSINV({q}^(1/{n}))*$B${p2})*1000"
    q1 = E.row([f"One CRP-60 (60 cells, all roll {BAD})", fast(60, 0.5), fast(60, 0.95), fast(60, 0.05), None, "Bell-curve spread between cells assumed"], [None] + ["#,##0"] * 3, REDF, True)
    q2 = E.row(["First of the three pilot CRP-60s (180 cells)", fast(180, 0.5), fast(180, 0.95), fast(180, 0.05)], [None] + ["#,##0"] * 3)
    E.text("No tested cell got past 4.7 mA/cm². The climb from there to 10 is a projection.")
    E.text(f"KM-150 and roll {GOOD} crossover", True, 11, 1)
    E.head(["Largest value in any cell at 2500 h, mA/cm²", "KM-150", f"KM-120E, roll {GOOD}", "", "", ""], height=32)
    f1, f2 = F, F + 39
    good_rows = [F + i for i, o in enumerate(order) if res.loc[o].roll == GOOD]
    z1 = E.row(["Worst cell", f"=MAX('Crossover by cell'!K{f1}:K{f2})", "=MAX(" + ",".join(f"'Crossover by cell'!K{i}" for i in good_rows) + ")", None, None, "Limit is 10"], [None, "0.00", "0.00"])
    z2 = E.row(["Largest growth over 2500 h", f"=MAX('Crossover by cell'!M{f1}:M{f2})", "=MAX(" + ",".join(f"'Crossover by cell'!M{i}" for i in good_rows) + ")", None, None,
                "At this pace voltage, not crossover, ends life"], [None, "0.00", "0.00"])
    E.text("What this cannot tell you: whether something new sets in after 2,500 h (a faster decay, a pinhole), or how dust, altitude, starts and stops change things. None of it was tested.", gap=1)

    # ---- Pilot stacks
    P.head(["", "Run hours", "Date", "Note"], height=20)
    P.row(["On load", 0, PILOT_START, "From T. Patterson's e-mail"], [None, "#,##0", "d mmm yyyy"])
    s0 = P.r - 1
    for nm, dt in (("Monday 14 Dec 2026", datetime(2026, 12, 14, 8)), ("Friday 18 Dec 2026 (planned signing)", datetime(2026, 12, 18, 8)),
                   ("Friday 29 Jan 2027: have them swapped by here", datetime(2027, 1, 29, 8))):
        r = P.r; P.row([nm, f"=(C{r}-C{s0})*24", dt, ""], [None, "#,##0", "d mmm yyyy"], GRNF if "swap" in nm else None, "swap" in nm)
    sw_row = P.r - 1
    for nm, src in (("Early: first cell of 180 reaches the limit (1 in 20 chance by here)", f"C{q2}"), ("Likely: first cell of 180 reaches the limit", f"B{q2}"),
                    ("Any one given unit, likely", f"B{q1}")):
        r = P.r; P.row([nm, f"='CRP-60 life'!{src}", f"=C{s0}+B{r}/24", "Projection"], [None, "#,##0", "d mmm yyyy"], REDF)
        if nm.startswith("Early"): early = r
        if nm.startswith("Likely"): likely = r
    r = P.r
    P.row(["Highest crossover expected among the 180 cells on the swap date, mA/cm²",
           f"=1/('CRP-60 life'!B{p3}-B{sw_row}/1000*('CRP-60 life'!B{p1}+NORMSINV(0.5^(1/180))*'CRP-60 life'!B{p2}))", None, "Limit is 10"], [None, "0.0"])
    P.r += 1
    for t in ["At the limit the exhaust hydrogen monitor locks the unit out and it cannot be reset on site: the repeater goes dark until the stack is changed.",
              "Assumes site conditions wear the membrane as the test stands did. Real air, altitude and temperature swings could move the date either way.",
              "The overnight recovery runs at each checkpoint in the test do not happen on site. Their effect on membrane wear is not known."]:
        P.text(t)

    # ---- Data checks
    D.head(["What", "Evidence", "What was done", "Effect"], height=20)
    old, new = ratio.loc[CT3_STACK, "to1240"], ratio.loc[CT3_STACK, "after"]
    dv = (vw.loc[CT3_STACK][[0, 500, 1000]] - vw_raw.loc[CT3_STACK][[0, 500, 1000]]).mean() * 1e3
    chk = [
        ("RTL-2607 (KM-120E, ST-3): current was 82 A, not 80 A, from start to 1240 h",
         f"MC-2609-114: CT SN 40233 read 2.4% low. Load bank shunt / display was {old:.3f} up to 1240 h and {new:.3f} after the swap, a step of {100*(old/new-1):.1f}%. "
         "The ratio was already off at the first hour on load and steady until the swap.",
         f"Voltages at 0, 500 and 1000 h re-read from each cell's own curve at a true 80 A (adds {dv[0]:.1f}, {dv[500]:.1f} and {dv[1000]:.1f} mV on average). 1500 h on needs no change.",
         "Start voltage had looked too low, so decay looked too slow: 4.46 becomes 5.95 µV/h on Elizabeth's two-point method."),
        ("RTL-2603 (KM-150, ST-3, campaign 1): not affected",
         f"Shunt / display was {ratio.loc['RTL-2603'].mean():.3f} all through, the same as after the CT swap. The error came in between campaigns. The ST-3 power trip on 8 Jul is the likely moment; not proven.",
         "Used as recorded.", "None"),
        ("RTL-2601 (KM-150) at 2500 h: no overnight recovery",
         f"Station log 2 Jun: chiller down, curve run straight off load. Curve sits {gap.loc['RTL-2601', 2500]:+.1f} mV from the on-load trace; at other checkpoints it is about 8 mV above it.",
         "2500 h voltage left out; slope from 0 to 2000 h. The on-load trace, which needs no recovery, gives the same rate to 2500 h. LSV was run next day and is used.",
         "KM-150 had looked worse than it is: 10.81 becomes 7.22 µV/h for this stack."),
        ("RTL-2608 cell 3 (KM-150): electrical short, not crossover",
         f"0.4 V reading jumps from 1.5 to 5.2 mA/cm² between 1000 and 1500 h. The LSV line turns steep (slope 0.4 to {sw.loc[('RTL-2608', 3), 2500]:.1f} mA/cm² per V), while its zero-volt reading stays at 1.3. "
         "Tie rods were re-torqued from 8.0 to 9.5 N·m at 1000 h.",
         "Short removed by the straight-line fit. Cell kept.",
         "Elizabeth's 'worst cell about the same for both' compared this short with a real leak in RTL-2604 cell 2."),
        (f"KM-120E came from two rolls that behave differently",
         f"Crossover at 2500 h: roll {GOOD} {xw[2500][res.roll==GOOD].min():.1f} to {xw[2500][res.roll==GOOD].max():.1f}, roll {BAD} {xw[2500][res.roll==BAD].min():.1f} to {xw[2500][res.roll==BAD].max():.1f} mA/cm². Both rolls sit side by side in all four stacks, with the same coating batch and GDL lots.",
         "Reported separately.", "This is the main finding."),
        ("New MEAs do not show which roll they are from",
         f"At 0 h: roll {GOOD} {xw[0][res.roll==GOOD].mean():.2f}, roll {BAD} {xw[0][res.roll==BAD].mean():.2f} mA/cm². MEA thickness {res.thick_um[res.roll==GOOD].mean():.0f} and {res.thick_um[res.roll==BAD].mean():.0f} µm. All 80 passed Corvane's screen.",
         "Growth at 1000 h does separate them: every bad-roll cell grew by "
         f"{(xw[1000]-xw[0])[res.roll==BAD].min():.2f} or more, every other cell by {(xw[1000]-xw[0])[res.roll!=BAD].max():.2f} or less.",
         "A 1000 h run per roll would catch this. Today's screen does not."),
        ("RTL-2603 cell 6 reads 0 V from 812 to 844 h", "Loose monitor connector, station log 20 Mar.", "Those 17 readings left out.", "None on checkpoints"),
        ("Active area", "Old drawing says 108 cm²; T. Patterson confirms 100 cm² active.", "100 cm² used.", "None"),
        ("Stops between checkpoints", "One to three trips per stack give a small temporary voltage rise.", "Decay is taken from checkpoints, where every stack had the same recovery.", "None"),
    ]
    for c in chk: D.row(c, wrap=True, height=8 + 13.5 * max(int(np.ceil(len(t) * 1.12 / w)) for t, w in zip(c, (30, 52, 52, 40))))
    D.text("Station current against load bank shunt (shunt is good to 2%, not calibrated; only a step inside a run matters)", True, 11, 1)
    D.head(["Stack", "Shunt / display, 0 to 1240 h", "Shunt / display, after 1240 h", "Step"], height=20)
    for s in K150 + K120:
        r = D.r; D.row([s, ratio.loc[s, "to1240"], ratio.loc[s, "after"], f"=B{r}/C{r}-1"], [None, "0.0000", "0.0000", "0.0%"], NOTE if s == CT3_STACK else None)

    # ---- Sensitivity
    Q.text("Voltage decay, µV/h", True, 11)
    Q.head(["Method", "KM-150", f"KM-120E roll {GOOD}", f"KM-120E roll {BAD}", f"Roll {GOOD} slower by", "95% range"])
    def sens(name, col, skip=()):
        g = res[~res.index.get_level_values(0).isin(skip)].groupby(["roll", "stack"])[col].mean()
        k1 = res[(res.mea == "KM-150") & ~res.index.get_level_values(0).isin(skip)].groupby(level=0)[col].mean()
        w = welch(k1, g[GOOD]); m = k1.mean()
        Q.row([name, m, g[GOOD].mean(), g[BAD].mean(), w[0] / m, f"{100*w[1]/m:.0f}% to {100*w[2]/m:.0f}%"], [None, "0.00", "0.00", "0.00", "0%"])
        Q.ws.cell(Q.r - 1, 6).alignment = Alignment(horizontal="right")
    sens("Slope through checkpoints (used)", "rate")
    sens("First and last usable checkpoint only", "endpt")
    sens("On-load trace, last 24 h before each checkpoint, 500 to 2500 h", "onload")
    sens("Leave out both repaired stacks (RTL-2601 and RTL-2607)", "rate", ("RTL-2601", "RTL-2607"))
    mid = res[~res.index.get_level_values(1).isin([1, 10])]
    k1, g1, g2 = mid[mid.mea == "KM-150"].groupby(level=0).rate.mean(), mid[mid.roll == GOOD].groupby(level=0).rate.mean(), mid[mid.roll == BAD].groupby(level=0).rate.mean()
    w = welch(k1, g1)
    Q.row(["Leave out end cells 1 and 10", k1.mean(), g1.mean(), g2.mean(), w[0] / k1.mean(), f"{100*w[1]/k1.mean():.0f}% to {100*w[2]/k1.mean():.0f}%"], [None, "0.00", "0.00", "0.00", "0%"])
    Q.ws.cell(Q.r - 1, 6).alignment = Alignment(horizontal="right")
    Q.text("Every route says the same: roll 26-0688 and KM-150 cannot be told apart on voltage decay.")
    Q.text("Crossover growth in roll 26-0719: which pattern predicts the 2500 h reading from the 0 to 2000 h data?", True, 11, 1)
    Q.head(["Pattern", "Average miss, mA/cm²", "Typical miss, mA/cm²", "First tested cell at 10, h", "Typical tested cell at 10, h"], height=44)
    for i, m in enumerate(models):
        Q.row(list(m), [None, "+0.00;-0.00", "0.00", "#,##0", "#,##0"], GRNF if i == 2 else None)
    Q.text("The first two patterns fall short of what was measured at 2500 h, so their longer lives are too hopeful. Steady thinning fits and has a physical reason.")
    Q.text("Recoverable voltage loss", True, 11, 1)
    Q.head(["Gap at each checkpoint, mV"] + HOURS[1:], [None] + [hh] * 5, height=20)
    for s in K150 + K120:
        Q.row([s] + [None if (s, h) == NO_RECOVERY else gap.loc[s, h] for h in HOURS[1:]], [None] + ["0.0"] * 5)
    Q.text(f"The gap does not grow with age. Fitting the stretches after each recovery gives a plateau of {amp:.1f} mV, two-thirds reached in {tau:.0f} h. Longest stretch tested without recovery: 500 h.")

    # ---- Elizabeth vs this

… (the rest is in the original file)
```

## KM-120E\_note\_to\_Bradley.docx

[Open the file](output/KM-120E_note_to_Bradley.docx) · Word document, 257 KB

**To:** Bradley Hall, Chamisal Remote Power **From:** Beatriz Peterson, Robledo Test Laboratories  
**Date:** December 14, 2026 **Project:** 26-0147

**Short answer.** KM-120E does not last longer than KM-150. One of the two membrane rolls we tested is wearing thin, and your three pilot CRP-60s near Hatch are built entirely from that roll. Don’t sign the order. Keep shipping KM-150, and print 7,000 hours on the datasheet, not 10,000.

#### Most urgent: the three pilot units

Thuy tells us all three use membrane roll 26-0719. In our test, all 20 cells from that roll let more and more hydrogen seep through the membrane (“crossover”). At that pace the first pilot unit reaches the lockout limit around the end of February, possibly by mid-February. The lockout can’t be cleared in the field, so that repeater goes dark.

**Swap all three for KM-150 stacks by January 29.** Until then, have someone log each unit’s exhaust hydrogen reading every week, pull any unit that climbs early, and don’t bypass the lockout. A clean run so far is no comfort: at about 1,000 hours, where the pilots are today, our cells from this roll were only at 2 on a scale where 10 is the limit.

#### 1. Does KM-120E decay slower?

**No.** The 40 KM-120E cells came from two rolls, side by side in all four stacks, and the two behave very differently.

| **Voltage: the good roll is no better than KM-150**                                                                            | **Hydrogen: the other roll is heading for lockout**                                                                                                                                                               |
|--------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| (picture: Bar chart: voltage lost per 1,000 hours. KM-150 7.4 mV, KM-120E roll 26-0688 7.2 mV, roll 26-0719 4.3 mV.) | (picture: Line chart: crossover in each cell. KM-150 and roll 26-0688 stay flat below 2; roll 26-0719 climbs to between 2.4 and 4.7 at 2,500 hours and is projected to pass 10 from about 3,200 hours.) |

*Left: each dot is one stack. Right: each line is one cell; dashed lines are our projection.*

- **Roll 26-0688 matches KM-150.** It loses 7.2 mV per 1,000 hours against 7.4. That is 3% slower, with a 95% range from 4% faster to 9% slower, so we can’t tell them apart. For this roll, the data rule out anything near 36%.

- **Roll 26-0719 looks 42% better for a bad reason.** A thinning membrane has less electrical resistance, and that props up the voltage while the membrane wears out. The resistance drop we measured is big enough to explain the whole gain.

**About the 36%.** Elizabeth’s arithmetic is right. Two faults in our testing fed it. One KM-150 stack had its last reading taken without the overnight rest the others got, so it looked worse than it was. One KM-120E stack ran at 82 A instead of 80 A for its first 1,240 hours because our current sensor read low, which hid some of its decay. Fixing both brings 36% down to about 22%. Roll 26-0719 accounts for nearly all of what is left. Please take the 36% and the 12,700 hours out of your slides.

#### 2. How many hours from a CRP-60?

| **CRP-60 built with**                | **Expect** | **Plan on** | **What ends it** |
|--------------------------------------|------------|-------------|------------------|
| KM-150                               | 8,000 h    | 7,200 h     | Voltage down 10% |
| KM-120E, if the roll is like 26-0688 | 8,300 h    | 7,400 h     | Voltage down 10% |
| KM-120E, if the roll is like 26-0719 | 3,000 h    | 2,700 h     | Hydrogen lockout |

*“Plan on” is the figure about 95 in 100 units should beat. All are for nonstop running at rated load, projected from 2,500-hour tests.*

**For the datasheet, KM-150 only:** “7,000 hours, projected from 2,500-hour tests at rated load.” The data don’t support 10,000. By then KM-150 would be down about 12%, past your own 10% line. Part of that is about 8 mV that our test stacks won back in their overnight rests and a nonstop unit never does. I would print no life figure for KM-120E.

#### 3. Do you sign? What I’d do in your shoes

1.  **Don’t sign.** Your 4,000 pieces will be cut from new rolls nobody has tested. One of the two we did test went bad, and Corvane’s crossover screen passed both, because the two rolls look the same when new.

2.  **Ask Corvane what was different about roll 26-0719,** and what keeps it from happening again.

3.  **If you still want KM-120E, for price say, approve it roll by roll.** Run 10 cells from each roll for 1,000 hours (six to seven weeks) and reject the roll if crossover in any cell grows by more than 0.15 mA/cm². That test would have sorted all 40 of our KM-120E cells correctly. Longer life is not a reason to switch.

4.  **Let us keep the eight stacks for now** instead of shipping them back. I’d like to open some 26-0719 cells to confirm the thinning, and put KM-150 stacks back on load. Another 2,500 hours takes about four months and is the quickest route to a stronger datasheet number. This is new work, so we would quote it first.

#### What the data can’t tell you

- **How the new rolls will behave.** Two rolls are too few to give you odds.

- **What happens after 2,500 hours.** Every life figure here assumes wear carries on at the same pace. Run hours from KM-150 units already in the field would be the best check; please send any you have.

- **What sites do to a stack.** Dust, altitude, and starts and stops were not tested.

**For Thuy:** one KM-150 cell developed a small electrical short after we re-torqued its stack from 8.0 to 9.5 N·m. We can’t prove the link, but I’d hold production at 8.0.
