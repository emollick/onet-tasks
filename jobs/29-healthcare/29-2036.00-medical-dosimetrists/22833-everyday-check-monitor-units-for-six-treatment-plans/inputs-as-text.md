# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BSMP\_QP-07\_independent\_MU\_check\_rev5.docx

[Open the file](inputs/BSMP_QP-07_independent_MU_check_rev5.docx) · Word document, 38 KB

**QP-07 Independent MU check: 3D conformal and electron plans**

| **Revision** | **Effective** | **Owner**     | **Applies to**                                            |
|--------------|---------------|---------------|-----------------------------------------------------------|
| 5            | 2025-01-13    | Andre Nichols | All client sites. IMRT, VMAT and SBRT plans follow QP-09. |

#### 1. Purpose

Every 3D and electron plan gets an MU check, independent of the planning system, before the first fraction. The dosimetrist does the check. The physicist reviews and signs it.

#### 2. Independence

Use the site's current hand-calculation data set and the geometry in the plan report. Do not use output, scatter or depth factors taken from the plan being checked.

#### 3. Prescription

Confirm that dose per fraction, number of fractions, total dose and prescription point or isodose on the plan match the signed prescription. Confirm that the field doses add up to the reference point dose the prescription calls for.

#### 4. Photon fields

Check MU = field dose at the reference point / (output x ISF x Sc x Sp x TMR x OAR x WF x CF)

- ISF = (SCD / SPD) squared.

- Equivalent square of a rectangle = 2ab / (a + b). Asymmetric jaws: use the full opening.

- Sc uses the jaw equivalent square at isocenter.

- Blocked equivalent square = jaw equivalent square x square root of (MLC open area / jaw area). Scale it to the plane of the reference point, and use that for Sp and TMR.

- TMR and OAR use the effective (water-equivalent) depth.

- OAR uses the radial distance of the reference point from the central axis at the isocenter plane.

- WF is for wedged fields, CF for fields that enter through the couch.

- Interpolate linearly in all tables. Report check MU to 0.1.

#### 5. Electron fields

Electrons are calculated at dmax on the central axis from the data set's output, insert factor and prescription isodose, for the SSD at which the patient will be treated.

#### 6. Action levels

Difference (%) = (plan MU - check MU) / check MU x 100. The plan difference is the same comparison made on dose: the total reference point dose that the plan MU deliver by the check factors, against the planned reference point dose.

| **Case**                              | **Plan** | **Any one field** |
|---------------------------------------|----------|-------------------|
| Photon, pelvis, abdomen, spine, brain | +/- 3%   | +/- 5%            |
| Photon, thorax or breast tangents     | +/- 4%   | +/- 5%            |
| Electron                              | +/- 5%   | +/- 5%            |

#### 7. Outside the action level

- Recheck your own entries first.

- Find the likely cause and state it on the record, with the check MU and the dose per fraction the plan MU would deliver.

- Mark the plan HOLD. Do not change the client's MU. The client's planner corrects the plan and sends it again, and the physicist clears it before treatment.

#### 8. The record

One Excel workbook per batch, named site_MU_check_date, containing:

- A cover page for the physicist: each plan with its prescription, plan difference, largest field difference, action level, result (PASS or HOLD), first treatment date and any comment, plus lines for "checked by" and "reviewed by". The physicist's line stays blank.

- One page per plan with the geometry, every factor, check MU, plan MU and difference for each field, the plan difference, and the prescription check.

Each page prints on one sheet of letter paper.

## VAROC\_ClinaciX\_hand\_calc\_data\_rev7.xlsx

[Open the file](inputs/VAROC_ClinaciX_hand_calc_data_rev7.xlsx) · Excel workbook, 20 KB

**Sheet: Cover**

| Victoria Avenue Radiation Oncology Center (VAROC) |   |
|---|---|
| Hand-calculation beam data  -  Varian Clinac iX, S/N 5127 |   |
| Data set | VAROC-iX-HC, revision 7 |
| Effective | 2025-09-08 |
| Prepared by | Alan Reid, Box Springs Medical Physics Group |
| Reviewed by | Andre Nichols, Box Springs Medical Physics Group |
| Photon reference conditions |   |
| Output | 1.000 cGy/MU at dmax on central axis, 10 x 10 cm, SSD = 100 cm |
| 6X | dmax 1.5 cm; source-calibration distance SCD = 101.5 cm |
| 15X | dmax 3.0 cm; SCD = 103.0 cm |
| Electron reference conditions |   |
| Output | 1.000 cGy/MU at dmax on central axis, 10 x 10 cm cone with open insert, SSD = 100 cm (6, 9, 12, 16 MeV) |
| Daily output is held within 1% of these values; no output correction is applied in second checks. |   |
| Revision history |   |
| rev 4  2018-02 | Physical wedge tables removed (wedges retired). EDW only from this point. |
| rev 5  2019-10 | Tray factor kept for reference only. No block trays in clinical use since 2019-10. |
| rev 6  2022-06 | Couch factors added after IGRT couch top installed. |
| rev 7  2025-09 | Electron insert factors re-measured for 10 x 10 cone. All other tables confirmed at annual QA, no change. |

**Sheet: 6X TMR**

| 6X  Tissue-maximum ratio |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field size = side of equivalent square at the depth of the calculation point (cm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth in cm, water. Normalized to dmax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Equivalent square (cm) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 1.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 0.985 | 0.986 | 0.988 | 0.99 | 0.991 | 0.993 | 0.995 | 0.997 | 0.998 | 0.999 | 1 | 1 | 1 | 1 |
| 3 | 0.952 | 0.956 | 0.961 | 0.965 | 0.969 | 0.975 | 0.98 | 0.985 | 0.989 | 0.991 | 0.994 | 0.997 | 0.999 | 1 |
| 4 | 0.917 | 0.924 | 0.931 | 0.937 | 0.943 | 0.953 | 0.959 | 0.967 | 0.973 | 0.976 | 0.981 | 0.985 | 0.988 | 0.99 |
| 5 | 0.882 | 0.89 | 0.899 | 0.907 | 0.915 | 0.926 | 0.934 | 0.944 | 0.952 | 0.956 | 0.963 | 0.968 | 0.971 | 0.974 |
| 6 | 0.847 | 0.856 | 0.866 | 0.876 | 0.884 | 0.898 | 0.907 | 0.919 | 0.928 | 0.932 | 0.941 | 0.946 | 0.951 | 0.953 |
| 7 | 0.812 | 0.822 | 0.833 | 0.843 | 0.853 | 0.868 | 0.879 | 0.891 | 0.901 | 0.906 | 0.916 | 0.922 | 0.927 | 0.93 |
| 8 | 0.778 | 0.789 | 0.8 | 0.811 | 0.822 | 0.838 | 0.849 | 0.863 | 0.873 | 0.879 | 0.889 | 0.896 | 0.902 | 0.905 |
| 9 | 0.744 | 0.756 | 0.768 | 0.779 | 0.79 | 0.807 | 0.819 | 0.834 | 0.845 | 0.851 | 0.862 | 0.869 | 0.875 | 0.878 |
| 10 | 0.712 | 0.724 | 0.736 | 0.748 | 0.759 | 0.777 | 0.789 | 0.804 | 0.816 | 0.822 | 0.834 | 0.842 | 0.848 | 0.851 |
| 11 | 0.68 | 0.692 | 0.705 | 0.717 | 0.729 | 0.747 | 0.76 | 0.775 | 0.787 | 0.794 | 0.806 | 0.814 | 0.82 | 0.824 |
| 12 | 0.65 | 0.662 | 0.675 | 0.688 | 0.699 | 0.718 | 0.731 | 0.747 | 0.759 | 0.766 | 0.778 | 0.786 | 0.793 | 0.797 |
| 13 | 0.621 | 0.633 | 0.646 | 0.659 | 0.671 | 0.689 | 0.703 | 0.719 | 0.731 | 0.738 | 0.75 | 0.759 | 0.766 | 0.77 |
| 14 | 0.593 | 0.605 | 0.618 | 0.631 | 0.643 | 0.662 | 0.675 | 0.691 | 0.704 | 0.711 | 0.724 | 0.732 | 0.739 | 0.743 |
| 15 | 0.566 | 0.579 | 0.591 | 0.604 | 0.616 | 0.635 | 0.648 | 0.665 | 0.678 | 0.685 | 0.697 | 0.706 | 0.713 | 0.717 |
| 16 | 0.541 | 0.553 | 0.566 | 0.578 | 0.59 | 0.609 | 0.623 | 0.639 | 0.652 | 0.659 | 0.672 | 0.681 | 0.688 | 0.692 |
| 17 | 0.516 | 0.528 | 0.541 | 0.554 | 0.566 | 0.585 | 0.598 | 0.614 | 0.627 | 0.634 | 0.647 | 0.656 | 0.663 | 0.667 |
| 18 | 0.493 | 0.505 | 0.517 | 0.53 | 0.542 | 0.561 | 0.574 | 0.59 | 0.603 | 0.61 | 0.623 | 0.632 | 0.639 | 0.644 |
| 19 | 0.47 | 0.482 | 0.495 | 0.507 | 0.519 | 0.538 | 0.551 | 0.567 | 0.58 | 0.587 | 0.6 | 0.609 | 0.616 | 0.621 |
| 20 | 0.449 | 0.461 | 0.473 | 0.485 | 0.497 | 0.516 | 0.529 | 0.545 | 0.558 | 0.565 | 0.578 | 0.587 | 0.594 | 0.598 |
| 22 | 0.409 | 0.42 | 0.432 | 0.444 | 0.456 | 0.474 | 0.487 | 0.503 | 0.516 | 0.522 | 0.535 | 0.545 | 0.551 | 0.556 |
| 24 | 0.372 | 0.383 | 0.395 | 0.407 | 0.418 | 0.436 | 0.448 | 0.464 | 0.476 | 0.483 | 0.496 | 0.505 | 0.512 | 0.516 |
| 26 | 0.339 | 0.35 | 0.361 | 0.372 | 0.383 | 0.4 | 0.413 | 0.428 | 0.44 | 0.447 | 0.459 | 0.468 | 0.475 | 0.479 |
| 28 | 0.309 | 0.319 | 0.33 | 0.341 | 0.351 | 0.368 | 0.38 | 0.395 | 0.407 | 0.413 | 0.426 | 0.434 | 0.441 | 0.445 |
| 30 | 0.281 | 0.291 | 0.302 | 0.312 | 0.322 | 0.338 | 0.35 | 0.364 | 0.376 | 0.382 | 0.394 | 0.403 | 0.409 | 0.413 |

**Sheet: 15X TMR**

| 15X  Tissue-maximum ratio |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field size = side of equivalent square at the depth of the calculation point (cm). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth in cm, water. Normalized to dmax. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Equivalent square (cm) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0.978 | 0.98 | 0.982 | 0.984 | 0.986 | 0.988 | 0.99 | 0.991 | 0.992 | 0.993 | 0.994 | 0.995 | 0.996 | 0.996 |
| 5 | 0.955 | 0.959 | 0.962 | 0.966 | 0.969 | 0.973 | 0.976 | 0.978 | 0.98 | 0.981 | 0.984 | 0.985 | 0.987 | 0.987 |
| 6 | 0.932 | 0.936 | 0.941 | 0.946 | 0.95 | 0.956 | 0.959 | 0.963 | 0.965 | 0.967 | 0.97 | 0.972 | 0.974 | 0.975 |
| 7 | 0.907 | 0.913 | 0.918 | 0.924 | 0.929 | 0.936 | 0.94 | 0.945 | 0.948 | 0.95 | 0.954 | 0.956 | 0.959 | 0.96 |
| 8 | 0.882 | 0.889 | 0.895 | 0.902 | 0.907 | 0.915 | 0.92 | 0.925 | 0.929 | 0.931 | 0.936 | 0.939 | 0.941 | 0.943 |
| 9 | 0.858 | 0.865 | 0.872 | 0.879 | 0.885 | 0.894 | 0.899 | 0.905 | 0.909 | 0.911 | 0.916 | 0.92 | 0.923 | 0.924 |
| 10 | 0.833 | 0.841 | 0.849 | 0.856 | 0.862 | 0.872 | 0.877 | 0.884 | 0.888 | 0.891 | 0.896 | 0.9 | 0.903 | 0.905 |
| 11 | 0.809 | 0.817 | 0.825 | 0.833 | 0.84 | 0.85 | 0.856 | 0.862 | 0.867 | 0.87 | 0.876 | 0.88 | 0.883 | 0.885 |
| 12 | 0.786 | 0.794 | 0.802 | 0.81 | 0.817 | 0.828 | 0.834 | 0.841 | 0.846 | 0.849 | 0.855 | 0.86 | 0.863 | 0.865 |
| 13 | 0.763 | 0.771 | 0.78 | 0.788 | 0.795 | 0.806 | 0.812 | 0.82 | 0.825 | 0.828 | 0.835 | 0.839 | 0.843 | 0.845 |
| 14 | 0.74 | 0.749 | 0.757 | 0.766 | 0.773 | 0.784 | 0.791 | 0.798 | 0.804 | 0.807 | 0.814 | 0.819 | 0.822 | 0.825 |
| 15 | 0.718 | 0.727 | 0.736 | 0.744 | 0.752 | 0.763 | 0.77 | 0.778 | 0.783 | 0.787 | 0.794 | 0.799 | 0.802 | 0.805 |
| 16 | 0.696 | 0.705 | 0.714 | 0.723 | 0.731 | 0.742 | 0.749 | 0.757 | 0.763 | 0.766 | 0.774 | 0.779 | 0.783 | 0.785 |
| 17 | 0.675 | 0.685 | 0.694 | 0.703 | 0.711 | 0.722 | 0.729 | 0.737 | 0.743 | 0.746 | 0.754 | 0.759 | 0.763 | 0.766 |
| 18 | 0.655 | 0.664 | 0.674 | 0.682 | 0.691 | 0.702 | 0.709 | 0.717 | 0.723 | 0.727 | 0.735 | 0.74 | 0.744 | 0.747 |
| 19 | 0.635 | 0.645 | 0.654 | 0.663 | 0.671 | 0.683 | 0.69 | 0.698 | 0.704 | 0.708 | 0.716 | 0.721 | 0.725 | 0.728 |
| 20 | 0.616 | 0.626 | 0.635 | 0.644 | 0.652 | 0.664 | 0.671 | 0.679 | 0.686 | 0.689 | 0.697 | 0.703 | 0.707 | 0.71 |
| 22 | 0.58 | 0.589 | 0.598 | 0.607 | 0.615 | 0.627 | 0.635 | 0.643 | 0.65 | 0.653 | 0.661 | 0.667 | 0.672 | 0.674 |
| 24 | 0.545 | 0.554 | 0.564 | 0.573 | 0.581 | 0.593 | 0.6 | 0.609 | 0.615 | 0.619 | 0.627 | 0.633 | 0.638 | 0.641 |
| 26 | 0.512 | 0.522 | 0.531 | 0.54 | 0.548 | 0.56 | 0.568 | 0.576 | 0.583 | 0.587 | 0.595 | 0.601 | 0.606 | 0.609 |
| 28 | 0.482 | 0.491 | 0.5 | 0.509 | 0.517 | 0.529 | 0.537 | 0.545 | 0.552 | 0.556 | 0.564 | 0.571 | 0.575 | 0.578 |
| 30 | 0.453 | 0.462 | 0.472 | 0.48 | 0.488 | 0.5 | 0.508 | 0.516 | 0.523 | 0.527 | 0.535 | 0.541 | 0.546 | 0.549 |

**Sheet: Sc Sp**

| Collimator scatter (Sc) and phantom scatter (Sp) |   |   |   |   |
|---|---|---|---|---|
| Sc: equivalent square of the jaw setting, at isocenter. MLC is tertiary and does not change Sc. EDW fields: use the initial open jaw setting. |   |   |   |   |
| Sp: equivalent square of the MLC-shaped field at the depth of the calculation point. |   |   |   |   |
| Eq. sq. (cm) | 6X Sc | 6X Sp | 15X Sc | 15X Sp |
| 4 | 0.956 | 0.972 | 0.95 | 0.973 |
| 5 | 0.966 | 0.978 | 0.962 | 0.98 |
| 6 | 0.975 | 0.984 | 0.972 | 0.986 |
| 8 | 0.989 | 0.993 | 0.988 | 0.994 |
| 10 | 1 | 1 | 1 | 1 |
| 12 | 1.009 | 1.005 | 1.008 | 1.004 |
| 15 | 1.018 | 1.012 | 1.017 | 1.009 |
| 20 | 1.03 | 1.02 | 1.027 | 1.015 |
| 25 | 1.037 | 1.026 | 1.033 | 1.019 |
| 30 | 1.042 | 1.031 | 1.038 | 1.022 |
| 40 | 1.048 | 1.038 | 1.043 | 1.026 |

**Sheet: EDW**

| Enhanced dynamic wedge factors, central axis |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Symmetric Y jaws. Full Y field length at isocenter (cm). Factor is independent of X field size and depth within 0.5%. |   |   |   |   |   |   |   |
| 6X |   |   |   |   |   |   |   |
| Y (cm) | EDW10 | EDW15 | EDW20 | EDW25 | EDW30 | EDW45 | EDW60 |
| 4 | 0.982 | 0.972 | 0.963 | 0.953 | 0.942 | 0.904 | 0.844 |
| 6 | 0.971 | 0.957 | 0.943 | 0.928 | 0.912 | 0.857 | 0.775 |
| 8 | 0.96 | 0.941 | 0.921 | 0.901 | 0.881 | 0.81 | 0.711 |
| 10 | 0.948 | 0.924 | 0.899 | 0.874 | 0.849 | 0.765 | 0.652 |
| 12 | 0.936 | 0.906 | 0.876 | 0.847 | 0.817 | 0.72 | 0.598 |
| 14 | 0.922 | 0.887 | 0.852 | 0.818 | 0.784 | 0.677 | 0.547 |
| 16 | 0.908 | 0.866 | 0.827 | 0.789 | 0.751 | 0.635 | 0.501 |
| 18 | 0.893 | 0.845 | 0.801 | 0.759 | 0.717 | 0.594 | 0.458 |
| 20 | 0.876 | 0.823 | 0.774 | 0.728 | 0.684 | 0.555 | 0.419 |
| 15X |   |   |   |   |   |   |   |
| Y (cm) | EDW10 | EDW15 | EDW20 | EDW25 | EDW30 | EDW45 | EDW60 |
| 4 | 0.985 | 0.977 | 0.969 | 0.96 | 0.951 | 0.918 | 0.867 |
| 6 | 0.976 | 0.964 | 0.952 | 0.939 | 0.926 | 0.878 | 0.806 |
| 8 | 0.967 | 0.951 | 0.934 | 0.917 | 0.9 | 0.838 | 0.749 |
| 10 | 0.957 | 0.937 | 0.916 | 0.895 | 0.873 | 0.799 | 0.696 |
| 12 | 0.947 | 0.922 | 0.897 | 0.871 | 0.846 | 0.76 | 0.646 |
| 14 | 0.936 | 0.906 | 0.877 | 0.848 | 0.818 | 0.722 | 0.599 |
| 16 | 0.925 | 0.89 | 0.856 | 0.823 | 0.79 | 0.684 | 0.556 |
| 18 | 0.913 | 0.873 | 0.835 | 0.798 | 0.761 | 0.648 | 0.515 |
| 20 | 0.9 | 0.855 | 0.813 | 0.772 | 0.732 | 0.612 | 0.477 |

**Sheet: OAR**

| Off-axis ratios, open field |   |   |   |   |   |
|---|---|---|---|---|---|
| Radial distance from central axis, projected to the isocenter plane (cm). Depth in cm. Average of crossplane and inplane profiles, 40 x 40 field. |   |   |   |   |   |
| 6X |   |   |   |   |   |
|   | Depth (cm) |   |   |   |   |
| Off-axis (cm) | 1.5 | 5 | 10 | 15 | 20 |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1.003 | 1.003 | 1.002 | 1.002 | 1.001 |
| 2 | 1.009 | 1.008 | 1.006 | 1.005 | 1.003 |
| 3 | 1.016 | 1.014 | 1.011 | 1.008 | 1.005 |
| 4 | 1.022 | 1.019 | 1.015 | 1.011 | 1.007 |
| 5 | 1.027 | 1.024 | 1.019 | 1.014 | 1.009 |
| 6 | 1.032 | 1.028 | 1.022 | 1.016 | 1.01 |
| 8 | 1.04 | 1.035 | 1.027 | 1.02 | 1.013 |
| 10 | 1.045 | 1.039 | 1.031 | 1.023 | 1.014 |
| 12 | 1.048 | 1.042 | 1.033 | 1.024 | 1.015 |
| 15 | 1.05 | 1.044 | 1.034 | 1.025 | 1.016 |
| 15X |   |   |   |   |   |
|   | Depth (cm) |   |   |   |   |
| Off-axis (cm) | 3 | 5 | 10 | 15 | 20 |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1.004 | 1.004 | 1.003 | 1.003 | 1.002 |
| 2 | 1.012 | 1.011 | 1.01 | 1.008 | 1.006 |
| 3 | 1.021 | 1.02 | 1.017 | 1.014 | 1.011 |
| 4 | 1.028 | 1.026 | 1.023 | 1.019 | 1.015 |
| 5 | 1.034 | 1.032 | 1.027 | 1.023 | 1.018 |
| 6 | 1.039 | 1.037 | 1.031 | 1.026 | 1.02 |
| 8 | 1.046 | 1.043 | 1.037 | 1.031 | 1.024 |
| 10 | 1.05 | 1.047 | 1.04 | 1.033 | 1.026 |
| 12 | 1.053 | 1.05 | 1.043 | 1.035 | 1.028 |
| 15 | 1.054 | 1.051 | 1.043 | 1.036 | 1.028 |

**Sheet: Couch &amp; tray**

| Couch and tray transmission |   |   |
|---|---|---|
| Couch factors apply to any field the plan report marks as entering through the couch. |   |   |
| Beam | 6X | 15X |
| Couch, posterior (gantry 180) | 0.978 | 0.986 |
| Couch, posterior oblique (gantry 110-165, 195-250) | 0.965 | 0.976 |
| Block tray (not in use since 2019-10) | 0.965 | 0.973 |

**Sheet: e- inserts**

| Electron insert factors, 10 x 10 cone, SSD 100 cm |   |   |   |   |
|---|---|---|---|---|
| Square Cerrobend inserts. Output at dmax relative to 10 x 10 open insert. |   |   |   |   |
| Rectangular inserts: square-root method, OF(a x b) = sqrt\[ OF(a x a) x OF(b x b) \]. |   |   |   |   |
| Side (cm) | 6 MeV | 9 MeV | 12 MeV | 16 MeV |
| 3 | 0.938 | 0.926 | 0.931 | 0.952 |
| 4 | 0.966 | 0.958 | 0.957 | 0.969 |
| 5 | 0.981 | 0.976 | 0.973 | 0.98 |
| 6 | 0.989 | 0.986 | 0.984 | 0.988 |
| 8 | 0.997 | 0.996 | 0.995 | 0.996 |
| 10 | 1 | 1 | 1 | 1 |
| Open cones, SSD 100 cm |   |   |   |   |
| Cone | 6 MeV | 9 MeV | 12 MeV | 16 MeV |
| 6 x 6 | 0.968 | 0.979 | 0.985 | 0.992 |
| 10 x 10 | 1 | 1 | 1 | 1 |
| 15 x 15 | 0.998 | 0.994 | 0.989 | 0.982 |
| 20 x 20 | 1.002 | 0.986 | 0.975 | 0.963 |
| 25 x 25 | 0.994 | 0.969 | 0.957 | 0.942 |

**Sheet: e- eff SSD**

| Electron effective SSD (cm) |   |   |   |   |
|---|---|---|---|---|
| Measured from output at dmax, gaps 0 to 15 cm beyond SSD 100. Use equivalent square of the insert. |   |   |   |   |
| Output at gap g relative to SSD 100:  \[ (SSDeff + dmax) / (SSDeff + dmax + g) \]^2 |   |   |   |   |
| Eq. sq. (cm) | 6 MeV | 9 MeV | 12 MeV | 16 MeV |
| 4 | 58.4 | 66.1 | 70.8 | 75.9 |
| 5 | 65.2 | 72.8 | 77 | 81.2 |
| 6 | 71 | 77.6 | 81.4 | 84.9 |
| 8 | 78.1 | 83.2 | 86 | 88.8 |
| 10 | 82 | 86.4 | 88.7 | 90.6 |
| 15 | 85.9 | 89 | 90.8 | 92.1 |
| 20 | 87.3 | 90.1 | 91.5 | 92.8 |

**Sheet: e- depth dose**

| Electron percent depth dose, 10 x 10 cone, SSD 100 cm |   |   |   |   |
|---|---|---|---|---|
| Change in R90 and R80 at SSD up to 110 cm is under 1 mm for inserts 5 x 5 and larger. |   |   |   |   |
| Parameter (cm) | 6 MeV | 9 MeV | 12 MeV | 16 MeV |
| dmax | 1.3 | 2.1 | 2.8 | 3.2 |
| R90 | 1.8 | 2.8 | 3.9 | 5.1 |
| R80 | 2 | 3 | 4.2 | 5.6 |
| R50 | 2.4 | 3.6 | 5 | 6.7 |
| Rp | 3 | 4.4 | 6 | 8.1 |

## VAROC\_plan\_packets\_2026-03-12.pdf

[Open the file](inputs/VAROC_plan_packets_2026-03-12.pdf) · PDF, 186 KB

```
--- page 1 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 1 of 7
Victoria Avenue Radiation Oncology Center
Transmittal
Plan packets for independent MU check
To
Box Springs Medical Physics Group,
Riverside, CA
From
Lucas Alvarez, dosimetry, VAROC
Sent
2026-03-12 10:05
Machine
Clinac iX, S/N 5127 (6X, 15X, 6-16 MeV
electrons)
Planning system
Eclipse 16.1, AAA, grid 2.5 mm,
heterogeneity on
Packets
6 plans, 14 fields
Contents
#
Patient ID
Plan ID
Site
Fields
First treatment
1
VA-20418
WBRT_6X
Whole brain
2
Mon 2026-03-16
2
VA-20427
T12-L3_APPA
Lumbar spine T12-L3
2
Mon 2026-03-16
3
VA-20402
LtBrst_Tang
Left breast
2
Tue 2026-03-17
4
VA-20431
LUL_3fld
Left upper lobe / hilum
3
Mon 2026-03-16
5
VA-20396
Pelvis_4fld
Pelvis
4
Wed 2026-03-18
6
VA-20377
LtBrst_Boost_9E
Left breast boost
1
Tue 2026-03-17
Notes
• Patient names are suppressed on export.
• Jaw positions, field sizes, MLC open areas and X/Y offsets are given at the isocenter plane (100 cm). X1/X2/Y1/Y2 are distances of
each jaw from the central axis.
• SPD is the distance from source to the plane of the reference point along the central axis.
• Effective depth is the CT density-scaled (water-equivalent) depth of the reference point along its ray line.
• The couch top is included in the dose calculation for fields marked "Yes".
• In the beam's-eye views the gold line is the jaw opening, blue is MLC, and the red cross is the reference point.

--- page 2 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 2 of 7
Victoria Avenue Radiation Oncology Center
Packet 1 of 6 - Treatment plan report
VA-20418 WBRT_6X
Course / plan
C1 / WBRT_6X
Site
Whole brain, C79.31
Prescription
300 cGy x 10 = 3000 cGy
Prescribed to
100% at reference point
Position
HFS, supine, thermoplastic mask
Planning CT
2026-03-10
Plan calculated
2026-03-11
Approved
Dr. Rachel Romero, 2026-03-11 16:42
Reference point
RP_MidBrain
Plan 3D max
106.8%
Fields
Field
1  RT LAT
2  LT LAT
Energy
6X
6X
Technique
STATIC, SAD
STATIC, SAD
Gantry / collimator / couch (deg)
270 / 0 / 0
90 / 0 / 0
X1 / X2 (cm)
9.5 / 9.5
9.5 / 9.5
Y1 / Y2 (cm)
7.5 / 9.8
7.5 / 9.8
Field X x Y (cm)
19.0 x 17.3
19.0 x 17.3
MLC open area (cm2)
283.4
283.4
Wedge
none
none
SSD, central axis (cm)
92.3
92.5
SPD (cm)
100.0
100.0
Ref. point offset X / Y (cm)
0.0 / 0.0
0.0 / 0.0
Ref. point depth, physical (cm)
7.7
7.5
Ref. point depth, effective (cm)
8.0
7.8
Enters through couch
No
No
Ref. point dose / fraction (cGy)
150.0
150.0
Monitor units
162
161
Reference point summary
Point
Dose / fraction (cGy)
Fractions
Total dose (cGy)
Total MU / fraction
RP_MidBrain
300.0
10
3000
323
Plan normalized to reference point at isocenter.
Planner note: Opposed laterals, flash 2 cm superior and posterior. MLC shielding for lenses and face.

--- page 3 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 3 of 7
Victoria Avenue Radiation Oncology Center
Packet 2 of 6 - Treatment plan report
VA-20427 T12-L3_APPA
Course / plan
C1 / T12-L3_APPA
Site
Lumbar spine T12-L3, C79.51
Prescription
400 cGy x 5 = 2000 cGy
Prescribed to
100% at reference point
Position
HFS, supine, knee wedge
Planning CT
2026-03-11
Plan calculated
2026-03-11
Approved
Dr. Ruben Sanders, 2026-03-12 08:15
Reference point
RP_VertBody
Plan 3D max
112.4%
Fields
Field
1  AP
2  PA
Energy
15X
15X
Technique
STATIC, SAD
STATIC, SAD
Gantry / collimator / couch (deg)
0 / 0 / 0
180 / 0 / 0
X1 / X2 (cm)
4.5 / 4.5
4.5 / 4.5
Y1 / Y2 (cm)
8.5 / 8.5
8.5 / 8.5
Field X x Y (cm)
9.0 x 17.0
9.0 x 17.0
MLC open area (cm2)
148.8
148.8
Wedge
none
none
SSD, central axis (cm)
89.1
88.8
SPD (cm)
103.0
97.0
Ref. point offset X / Y (cm)
0.0 / 0.0
0.0 / 0.0
Ref. point depth, physical (cm)
13.9
8.2
Ref. point depth, effective (cm)
13.6
8.5
Enters through couch
No
Yes
Ref. point dose / fraction (cGy)
140.0
260.0
Monitor units
171
259
Reference point summary
Point
Dose / fraction (cGy)
Fractions
Total dose (cGy)
Total MU / fraction
RP_VertBody
400.0
5
2000
430
Plan normalized to reference point in vertebral body.
Planner note: AP:PA weighted about 1:2 by reference point dose. Isocenter at mid-separation, reference point 3.0 cm posterior to isocenter.

--- page 4 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 4 of 7
Victoria Avenue Radiation Oncology Center
Packet 3 of 6 - Treatment plan report
VA-20402 LtBrst_Tang
Course / plan
C1 / LtBrst_Tang
Site
Left breast, C50.412
Prescription
267 cGy x 15 = 4005 cGy
Prescribed to
100% at reference point
Position
HFS, supine, breast board 10 deg, left
arm up
Planning CT
2026-03-06
Plan calculated
2026-03-10
Approved
Dr. Rachel Romero, 2026-03-11 17:05
Reference point
RP_LtBreast
Plan 3D max
107.6%
Fields
Field
1  MED TANG
2  LAT TANG
Energy
6X
6X
Technique
STATIC, SAD
STATIC, SAD
Gantry / collimator / couch (deg)
308 / 85 / 0
134 / 95 / 0
X1 / X2 (cm)
9.0 / 9.0
9.0 / 9.0
Y1 / Y2 (cm)
5.4 / 5.4
5.4 / 5.4
Field X x Y (cm)
18.0 x 10.8
18.0 x 10.8
MLC open area (cm2)
190.7
190.7
Wedge
EDW15OUT
EDW30IN
SSD, central axis (cm)
90.6
89.9
SPD (cm)
100.0
100.0
Ref. point offset X / Y (cm)
0.0 / 0.0
0.0 / 0.0
Ref. point depth, physical (cm)
9.4
10.1
Ref. point depth, effective (cm)
8.9
9.8
Enters through couch
No
No
Ref. point dose / fraction (cGy)
133.5
133.5
Monitor units
172
193
Reference point summary
Point
Dose / fraction (cGy)
Fractions
Total dose (cGy)
Total MU / fraction
RP_LtBreast
267.0
15
4005
365
Plan normalized to reference point at isocenter.
Planner note: Tangents, isocenter mid-breast. Posterior corners shaped with MLC. 2 cm anterior flash. Free breathing. Lateral tangent clears couch on
breast board.

--- page 5 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 5 of 7
Victoria Avenue Radiation Oncology Center
Packet 4 of 6 - Treatment plan report
VA-20431 LUL_3fld
Course / plan
C1 / LUL_3fld
Site
Left upper lobe / hilum, C34.12
Prescription
300 cGy x 10 = 3000 cGy
Prescribed to
97% isodose (100% = reference point)
Position
HFS, supine, arms up, wing board
Planning CT
2026-03-11
Plan calculated
2026-03-12
Approved
Dr. Ruben Sanders, 2026-03-12 08:31
Reference point
RP_LULmass
Plan 3D max
108.9%
Fields
Field
1  AP
2  PA
3  LPO
Energy
6X
6X
6X
Technique
STATIC, SAD
STATIC, SAD
STATIC, SAD
Gantry / collimator / couch (deg)
0 / 0 / 0
180 / 0 / 0
140 / 0 / 0
X1 / X2 (cm)
3.5 / 8.5
8.5 / 3.5
8.0 / 2.0
Y1 / Y2 (cm)
6.5 / 8.0
6.5 / 8.0
6.5 / 8.0
Field X x Y (cm)
12.0 x 14.5
12.0 x 14.5
10.0 x 14.5
MLC open area (cm2)
159.1
159.1
131.1
Wedge
none
none
none
SSD, central axis (cm)
88.6
87.9
86.9
SPD (cm)
99.0
101.0
98.8
Ref. point offset X / Y (cm)
3.0 / 1.5
-3.0 / 1.5
-3.0 / 1.5
Ref. point depth, physical (cm)
10.4
13.1
12.6
Ref. point depth, effective (cm)
8.3
10.9
9.1
Enters through couch
No
Yes
Yes
Ref. point dose / fraction (cGy)
110.0
99.3
100.0
Monitor units
122
131
123
Reference point summary
Point
Dose / fraction (cGy)
Fractions
Total dose (cGy)
Total MU / fraction
RP_LULmass
309.3
10
3093
376
Rx 300 cGy to the 97% isodose; reference point receives 309.3 cGy per fraction.
Planner note: Isocenter near midline for couch clearance. Reference point in solid tumor: 3.0 cm left, 1.0 cm anterior, 1.5 cm superior of isocenter. LPO is
off cord.

--- page 6 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 6 of 7
Victoria Avenue Radiation Oncology Center
Packet 5 of 6 - Treatment plan report
VA-20396 Pelvis_4fld
Course / plan
C1 / Pelvis_4fld
Site
Pelvis, post-op endometrium, C54.1
Prescription
180 cGy x 25 = 4500 cGy
Prescribed to
100% at reference point
Position
HFS, supine, full bladder
Planning CT
2026-03-04
Plan calculated
2026-03-09
Approved
Dr. Rachel Romero, 2026-03-10 12:20
Reference point
RP_Iso
Plan 3D max
104.1%
Fields
Field
1  AP
2  PA
3  RT LAT
4  LT LAT
Energy
15X
15X
15X
15X
Technique
STATIC, SAD
STATIC, SAD
STATIC, SAD
STATIC, SAD
Gantry / collimator / couch (deg)
0 / 0 / 0
180 / 0 / 0
270 / 0 / 0
90 / 0 / 0
X1 / X2 (cm)
8.3 / 8.3
8.3 / 8.3
6.0 / 6.0
6.0 / 6.0
Y1 / Y2 (cm)
8.5 / 9.0
8.5 / 9.0
8.5 / 9.0
8.5 / 9.0
Field X x Y (cm)
16.6 x 17.5
16.6 x 17.5
12.0 x 17.5
12.0 x 17.5
MLC open area (cm2)
260.2
260.2
199.5
199.5
Wedge
none
none
none
none
SSD, central axis (cm)
88.8
89.4
81.7
81.9
SPD (cm)
100.0
100.0
100.0
100.0
Ref. point offset X / Y (cm)
0.0 / 0.0
0.0 / 0.0
0.0 / 0.0
0.0 / 0.0
Ref. point depth, physical (cm)
11.2
10.6
18.3
18.1
Ref. point depth, effective (cm)
11.0
11.1
19.0
18.7
Enters through couch
No
Yes
No
No
Ref. point dose / fraction (cGy)
50.0
48.0
41.0
41.0
Monitor units
53
52
54
53
Reference point summary
Point
Dose / fraction (cGy)
Fractions
Total dose (cGy)
Total MU / fraction
RP_Iso
180.0
25
4500
212
Plan normalized to reference point at isocenter.
Planner note: Four-field box. Contrast in small bowel overridden to water.

--- page 7 of 7 ---
VAROC  |  exported 2026-03-12 09:58  |  Clinac iX S/N 5127
Page 7 of 7
Victoria Avenue Radiation Oncology Center
Packet 6 of 6 - Electron setup and MU sheet
VA-20377 LtBrst_Boost_9E
Course / plan
C1 / LtBrst_Boost_9E
Site
Left breast lumpectomy cavity, C50.412
Prescription
200 cGy x 5 = 1000 cGy
Prescribed to
90% isodose (100% = dmax, central
axis)
Prior phase
LtBrst_Tang, 4005 cGy / 15 fx,
completes 2026-03-16
Planning CT
2026-03-09 (boost rescan)
Position
HFS, supine, left arm up, en face
Approved
Dr. Rachel Romero, 2026-03-11 17:20
Setup
Item
Value
Energy
9 MeV electrons
Gantry / collimator / couch (deg)
34 / 0 / 0
Cone
10 x 10 cm
Insert
6.0 x 8.0 cm rectangular Cerrobend, no. E-0312, centered
SSD
105 cm (cone clears upper arm at 105)
Bolus
None
Cavity depth, posterior edge (cm)
2.6 from skin, CT
MU calculation (manual, L. Alvarez, 2026-03-11)
Factor
Value
Dose per fraction (cGy)
200
Prescription isodose
0.90
Output, 10 x 10 cone (cGy/MU)
1.000
Insert factor, 6 x 8
0.991
MU = 200 / (0.90 x 1.000 x 0.991)
224
MU per fraction entered in plan
224
```

## VAROC\_rx\_export\_2026-03-12.csv

[Open the file](inputs/VAROC_rx_export_2026-03-12.csv) · CSV table, 1 KB

| patient\_id | course | plan\_id | site | modality | technique | dose\_per\_fx\_cGy | fractions | total\_cGy | prescribed\_to | physician | rx\_signed | first\_tx | qa\_route |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VA-20377 | C1 | LtBrst\_Boost\_9E | Left breast boost | 9 MeV e- | En face electron | 200 | 5 | 1000 | 90% isodose | Romero | 2026-03-11 | 2026-03-17 | MU check |
| VA-20385 | C1 | Prost\_VMAT | Prostate/SV | 6X | VMAT 2 arcs | 250 | 28 | 7000 | PTV D95 | Sanders | 2026-03-05 | 2026-03-17 | Measured QA |
| VA-20396 | C1 | Pelvis\_4fld | Pelvis post-op | 15X | 3D 4-field | 180 | 25 | 4500 | Ref point 100% | Romero | 2026-03-10 | 2026-03-18 | MU check |
| VA-20402 | C1 | LtBrst\_Tang | Left breast | 6X | 3D tangents EDW | 267 | 15 | 4005 | Ref point 100% | Romero | 2026-03-11 | 2026-03-17 | MU check |
| VA-20411 | C1 | HN\_VMAT\_SIB | Oropharynx and neck | 6X | VMAT 3 arcs | 212 | 33 | 6996 | PTV70 D95 | Sanders | 2026-03-09 | 2026-03-18 | Measured QA |
| VA-20418 | C1 | WBRT\_6X | Whole brain | 6X | 3D opposed laterals | 300 | 10 | 3000 | Ref point 100% | Romero | 2026-03-11 | 2026-03-16 | MU check |
| VA-20427 | C1 | T12-L3\_APPA | Spine T12-L3 | 15X | 3D AP/PA | 400 | 5 | 2000 | Ref point 100% | Sanders | 2026-03-12 | 2026-03-16 | MU check |
| VA-20431 | C1 | LUL\_3fld | Left upper lobe | 6X | 3D 3-field | 300 | 10 | 3000 | 97% isodose | Sanders | 2026-03-12 | 2026-03-16 | MU check |
