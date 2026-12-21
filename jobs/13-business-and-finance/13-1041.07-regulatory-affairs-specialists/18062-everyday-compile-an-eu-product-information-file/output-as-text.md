# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HC-2207\_PIF\_Calculations.xlsx

[Open the file](output/HC-2207_PIF_Calculations.xlsx) · Excel workbook, 49 KB

**Sheet: Guide**

| HC-2207 Lavender &amp; Cedar Hand Cream: calculations behind the Product Information File |   |   |
|---|---|---|
| Tidewrack Body Co. \| Sehome Laboratories formula HC-2207 Rev 4 \| Assessor reference AJ-26-118 \| Version 1.0, 16 October 2026 |   |   |
| Blue figures are typed in from a source document, the assessor's request or the Regulation. Black figures are formulas. |   |   |
| Sheet | What it does | PIF table |
| Formula | Master formula, % w/w by raw material | A1-1 |
| RM breakdown | Raw materials split into substances; US names mapped to EU names | - |
| A1 Composition | One line per INCI name, total 100 % | A1-2 |
| Annex III and V | Regulated substances against their limits; preservative salts converted to acid | A1-3, A1-4 |
| Allergens | Compound plus lavender oil against the 0.001 % threshold; IFRA check | A1-5, A1-6 |
| Impurity lines | Each supplier limit carried into the product | - |
| A4 Impurities | Worst case per impurity | A4-1 |
| A6-A7 Exposure | SCCS exposure values and SED | A6-1 to A7-2 |
| Ingredient list | EU label text, generated in descending order | Part 1 |
| A9 Complaints | Sales, cases and cases per million units | A9-1 |
| Checks |   |   |
| Check | Detail | Result |
| Master formula totals 100 % | Formula sheet | OK |
| Composition totals 100 % | A1 Composition sheet | OK |
| Every raw material totals 100 % | RM breakdown sheet, column J | OK |
| All breakdown lines reach the composition | Total of A1 equals total of RM breakdown | OK |
| Preservatives within Annex V limits | Annex III and V sheet, column I | OK |
| Annex III maximum levels met | Annex III and V sheet, column E | OK |
| IFRA category 5C met | Allergens sheet | OK |
| All impurity lines reach the summary | A4 Impurities sheet | OK |
| Complaint types add up | A9 Complaints sheet | OK |

**Sheet: Formula**

| Master formula HC-2207 Rev 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: HC-2207\_Formula\_and\_RM\_Data.xlsx, sheet Master Formula, effective 11 Mar 2025. |   |   |   |   |   |   |   |
| RM code | Phase | Trade name | Supplier | % w/w | kg per batch | Batch size, kg | 2000 |
| RM-1001 | A | Purified Water USP | In-house RO/DI | 68.13 | 1362.6 |   |   |
| RM-1117 | A | Glycerin 99.5% USP, vegetable | Palouse Oleochemicals | 6 | 120 |   |   |
| RM-1242 | A | Xanthan Gum FNC-HV | Marlin Hydrocolloids | 0.3 | 6 |   |   |
| RM-1305 | A | Chelasoft GL-47 | Verdane Specialties | 0.2 | 4 |   |   |
| RM-2014 | B | Glucomul CG-80 | Verdane Specialties | 4 | 80 |   |   |
| RM-2051 | B | Shea Butter, refined | Sahel Lipids Trading | 5 | 100 |   |   |
| RM-2078 | B | MCT 60/40 | Palouse Oleochemicals | 6 | 120 |   |   |
| RM-2102 | B | Olivane SQ (olive squalane) | Iberoliva Derivados | 2 | 40 |   |   |
| RM-2130 | B | GMS 40 | Palouse Oleochemicals | 1.5 | 30 |   |   |
| RM-2166 | B | Silfluid DM-350 | Corbel Silicones | 1 | 20 |   |   |
| RM-2201 | B | Mixed Tocopherols T-70 | Iberoliva Derivados | 0.2 | 4 |   |   |
| RM-3008 | C | D-Panthenol 75 W | Verdane Specialties | 1 | 20 |   |   |
| RM-3040 | C | Colloidal Oat 200M | Red River Oat Ingredients | 1 | 20 |   |   |
| RM-3077 | C | Pacific Kelp Extract GW | Hecate Strait Botanicals | 2 | 40 |   |   |
| RM-4002 | C | Presarol PE-90 | Verdane Specialties | 1 | 20 |   |   |
| RM-4410 | C | Cedar Fern 88214 (fragrance) | Grasmere Aromatics | 0.45 | 9 |   |   |
| RM-4433 | C | Lavender Oil 38/40 | Distillerie Valbrune | 0.1 | 2 |   |   |
| RM-5001 | D | Citric Acid 50% solution | In-house (PRP-014) | 0.12 | 2.4 |   |   |
| Total |   |   |   | 100 | 2000 |   |   |

**Sheet: RM breakdown**

| Raw materials broken down to substances |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| % in product = % of raw material in formula x typical content / 100. Source: same workbook, sheet RM Composition (supplier composition statements). |   |   |   |   |   |   |   |   |   |
| RM code | Trade name | INCI name in source (US) | INCI name used here (EU) | CAS | EC | Typical % in RM | RM % in formula | % in product | RM adds up to 100 %? |
| RM-1001 | Purified Water USP | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 100 | 68.13 | 68.13 | OK |
| RM-1117 | Glycerin 99.5% USP, vegetable | Glycerin | Glycerin | 56-81-5 | 200-289-5 | 99.5 | 6 | 5.97 | OK |
| RM-1117 | Glycerin 99.5% USP, vegetable | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 0.5 | 6 | 0.03 | OK |
| RM-1242 | Xanthan Gum FNC-HV | Xanthan Gum | Xanthan Gum | 11138-66-2 | 234-394-2 | 100 | 0.3 | 0.3 | OK |
| RM-1305 | Chelasoft GL-47 | Tetrasodium Glutamate Diacetate | Tetrasodium Glutamate Diacetate | 51981-21-6 | 257-573-7 | 47 | 0.2 | 0.094 | OK |
| RM-1305 | Chelasoft GL-47 | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 53 | 0.2 | 0.106 | OK |
| RM-2014 | Glucomul CG-80 | Cetearyl Alcohol | Cetearyl Alcohol | 67762-27-0 | 267-008-6 | 80 | 4 | 3.2 | OK |
| RM-2014 | Glucomul CG-80 | Cetearyl Glucoside | Cetearyl Glucoside | 246159-33-1 | - | 20 | 4 | 0.8 | OK |
| RM-2051 | Shea Butter, refined | Butyrospermum Parkii (Shea) Butter | Butyrospermum Parkii Butter | 91080-23-8 | 293-515-7 | 100 | 5 | 5 | OK |
| RM-2078 | MCT 60/40 | Caprylic/Capric Triglyceride | Caprylic/Capric Triglyceride | 73398-61-5 | 277-452-2 | 100 | 6 | 6 | OK |
| RM-2102 | Olivane SQ (olive squalane) | Squalane | Squalane | 111-01-3 | 203-825-6 | 100 | 2 | 2 | OK |
| RM-2130 | GMS 40 | Glyceryl Stearate | Glyceryl Stearate | 31566-31-1 | 250-705-4 | 100 | 1.5 | 1.5 | OK |
| RM-2166 | Silfluid DM-350 | Dimethicone | Dimethicone | 63148-62-9 | - (polymer) | 100 | 1 | 1 | OK |
| RM-2201 | Mixed Tocopherols T-70 | Tocopherol | Tocopherol | 1406-66-2 | - | 70 | 0.2 | 0.14 | OK |
| RM-2201 | Mixed Tocopherols T-70 | Helianthus Annuus (Sunflower) Seed Oil | Helianthus Annuus Seed Oil | 8001-21-6 | 232-273-9 | 30 | 0.2 | 0.06 | OK |
| RM-3008 | D-Panthenol 75 W | Panthenol | Panthenol | 81-13-0 | 201-327-3 | 75 | 1 | 0.75 | OK |
| RM-3008 | D-Panthenol 75 W | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 25 | 1 | 0.25 | OK |
| RM-3040 | Colloidal Oat 200M | Avena Sativa (Oat) Kernel Flour | Avena Sativa Kernel Flour | 134134-86-4 | - | 100 | 1 | 1 | OK |
| RM-3077 | Pacific Kelp Extract GW | Glycerin | Glycerin | 56-81-5 | 200-289-5 | 49 | 2 | 0.98 | OK |
| RM-3077 | Pacific Kelp Extract GW | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 49.3 | 2 | 0.986 | OK |
| RM-3077 | Pacific Kelp Extract GW | Macrocystis Pyrifera Extract | Macrocystis Pyrifera Extract | 347174-92-9 | - | 1 | 2 | 0.02 | OK |
| RM-3077 | Pacific Kelp Extract GW | Sodium Benzoate | Sodium Benzoate | 532-32-1 | 208-534-8 | 0.5 | 2 | 0.01 | OK |
| RM-3077 | Pacific Kelp Extract GW | Potassium Sorbate | Potassium Sorbate | 24634-61-5 | 246-376-1 | 0.2 | 2 | 0.004 | OK |
| RM-4002 | Presarol PE-90 | Phenoxyethanol | Phenoxyethanol | 122-99-6 | 204-589-7 | 90 | 1 | 0.9 | OK |
| RM-4002 | Presarol PE-90 | Ethylhexylglycerin | Ethylhexylglycerin | 70445-33-9 | 408-080-2 | 10 | 1 | 0.1 | OK |
| RM-4410 | Cedar Fern 88214 (fragrance) | Fragrance (Parfum) | Parfum | Mixture | - | 100 | 0.45 | 0.45 | OK |
| RM-4433 | Lavender Oil 38/40 | Lavandula Angustifolia (Lavender) Oil | Lavandula Oil/Extract | 90063-37-9 / 8000-28-0 | 289-995-2 | 100 | 0.1 | 0.1 | OK |
| RM-5001 | Citric Acid 50% solution | Citric Acid | Citric Acid | 77-92-9 | 201-069-1 | 50 | 0.12 | 0.06 | OK |
| RM-5001 | Citric Acid 50% solution | Water (Aqua) | Aqua | 7732-18-5 | 231-791-2 | 50 | 0.12 | 0.06 | OK |
| Total |   |   |   |   |   |   |   | 100 |   |

**Sheet: A1 Composition**

| A1 Composition: one line per INCI name |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Added up over all raw materials at typical content. Table A1-2 of the PIF. |   |   |   |   |   |   |   |
| INCI name (EU) | % w/w | CAS | EC | Function | Raw material codes | Descending order? | Remark |
| Aqua | 69.562 | 7732-18-5 | 231-791-2 | Solvent | RM-1001, RM-1117, RM-1305, RM-3008, RM-3077, RM-5001 | OK |   |
| Glycerin | 6.95 | 56-81-5 | 200-289-5 | Humectant | RM-1117, RM-3077 | OK |   |
| Caprylic/Capric Triglyceride | 6 | 73398-61-5 | 277-452-2 | Emollient | RM-2078 | OK |   |
| Butyrospermum Parkii Butter | 5 | 91080-23-8 | 293-515-7 | Skin conditioning / emollient | RM-2051 | OK |   |
| Cetearyl Alcohol | 3.2 | 67762-27-0 | 267-008-6 | Emollient / emulsion stabilising | RM-2014 | OK |   |
| Squalane | 2 | 111-01-3 | 203-825-6 | Emollient | RM-2102 | OK |   |
| Glyceryl Stearate | 1.5 | 31566-31-1 | 250-705-4 | Emulsifying | RM-2130 | OK |   |
| Dimethicone | 1 | 63148-62-9 | - (polymer) | Skin protecting / emollient | RM-2166 | OK |   |
| Avena Sativa Kernel Flour | 1 | 134134-86-4 | - | Skin conditioning / absorbent | RM-3040 | OK |   |
| Phenoxyethanol | 0.9 | 122-99-6 | 204-589-7 | Preservative | RM-4002 | OK |   |
| Cetearyl Glucoside | 0.8 | 246159-33-1 | - | Emulsifying | RM-2014 | OK |   |
| Panthenol | 0.75 | 81-13-0 | 201-327-3 | Skin conditioning | RM-3008 | OK |   |
| Parfum | 0.45 | Mixture | - | Perfuming | RM-4410 | OK | Cedar Fern 88214, Grasmere Aromatics, Inc. |
| Xanthan Gum | 0.3 | 11138-66-2 | 234-394-2 | Viscosity controlling | RM-1242 | OK |   |
| Tocopherol | 0.14 | 1406-66-2 | - | Antioxidant | RM-2201 | OK |   |
| Ethylhexylglycerin | 0.1 | 70445-33-9 | 408-080-2 | Deodorant / skin conditioning | RM-4002 | OK |   |
| Lavandula Oil/Extract | 0.1 | 90063-37-9 / 8000-28-0 | 289-995-2 | Perfuming | RM-4433 | OK | Annex III label name. INCI name: Lavandula Angustifolia Oil |
| Tetrasodium Glutamate Diacetate | 0.094 | 51981-21-6 | 257-573-7 | Chelating | RM-1305 | OK |   |
| Helianthus Annuus Seed Oil | 0.06 | 8001-21-6 | 232-273-9 | Emollient (carrier) | RM-2201 | OK |   |
| Citric Acid | 0.06 | 77-92-9 | 201-069-1 | Buffering | RM-5001 | OK |   |
| Macrocystis Pyrifera Extract | 0.02 | 347174-92-9 | - | Skin conditioning | RM-3077 | OK |   |
| Sodium Benzoate | 0.01 | 532-32-1 | 208-534-8 | Preservative (carried in with kelp extract) | RM-3077 | OK |   |
| Potassium Sorbate | 0.004 | 24634-61-5 | 246-376-1 | Preservative (carried in with kelp extract) | RM-3077 | OK |   |
| Total | 100 |   |   |   |   |   |   |

**Sheet: Annex III and V**

| A1 Regulatory status: Annex V and Annex III substances |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Limits typed in from working knowledge of Regulation (EC) 1223/2009. The consolidated text of 1 September 2026 is not in the source folder: confirm the limits against it. |   |   |   |   |   |   |   |   |
| Annex V, preservatives |   |   |   |   |   |   |   |   |
| Substance | Entry and expression of limit | Level as added, % w/w | Molar mass as added, g/mol | Molar mass of acid, g/mol | Level as expressed in Annex V, % | Limit, % | Share of limit | Within limit? |
| Phenoxyethanol | V/29, as phenoxyethanol | 0.9 |   |   | 0.9 | 1 | 0.9 | OK |
| Sodium Benzoate | V/1, as benzoic acid; leave-on | 0.01 | 144.11 | 122.12 | 0.0085 | 0.5 | 0.0169 | OK |
| Potassium Sorbate | V/4, as sorbic acid | 0.004 | 150.22 | 112.13 | 0.003 | 0.6 | 0.005 | OK |
| Annex III, restricted substances |   |   |   |   |   |   |   |   |
| Substance | Entry | Level in product, % w/w | Max. in this product type, % | Within max.? | Other condition of the entry |   |   |   |
| Acetyl Cedrene | III, as added or amended by (EU) 2023/1545 | 0.0248 | None set | - | Name on label above 0.001 % |   |   |   |
| Alpha-Isomethyl Ionone | III/90 | 0.0054 | None set | - | Name on label above 0.001 % |   |   |   |
| Beta-Caryophyllene | III, as added or amended by (EU) 2023/1545 | 0.004 | None set | - | Name on label above 0.001 % |   |   |   |
| Camphor | III, as added or amended by (EU) 2023/1545 | 0.0004 | None set | - | Name on label above 0.001 % |   |   |   |
| Cedrus Atlantica Oil/Extract | III, as added or amended by (EU) 2023/1545 | 0.0007 | None set | - | Name on label above 0.001 %; peroxide value of the substance below 10 mmol/L |   |   |   |
| Citral | III/70 | 0.0004 | None set | - | Name on label above 0.001 % |   |   |   |
| Citronellol | III/86 | 0.0027 | None set | - | Name on label above 0.001 % |   |   |   |
| Coumarin | III/77 | 0.0081 | None set | - | Name on label above 0.001 % |   |   |   |
| Eugenol | III/71 | 0.0005 | None set | - | Name on label above 0.001 % |   |   |   |
| Evernia Prunastri Extract | III/91 | 0.0009 | None set | - | Name on label above 0.001 %; atranol and chloroatranol prohibited (Annex II), not detected |   |   |   |
| Geraniol | III/78 | 0.0014 | None set | - | Name on label above 0.001 % |   |   |   |
| Geranyl Acetate | III, as added or amended by (EU) 2023/1545 | 0.0008 | None set | - | Name on label above 0.001 % |   |   |   |
| Juniperus Virginiana Oil | III, as added or amended by (EU) 2023/1545 | 0.0315 | None set | - | Name on label above 0.001 % |   |   |   |
| Lavandula Oil/Extract | III, as added or amended by (EU) 2023/1545 | 0.1 | None set | - | Name on label above 0.001 % |   |   |   |
| Limonene | III/88 | 0.0163 | None set | - | Name on label above 0.001 %; peroxide value of the substance below 20 mmol/L |   |   |   |
| Linalool | III/84 | 0.0609 | None set | - | Name on label above 0.001 % |   |   |   |
| Linalyl Acetate | III, as added or amended by (EU) 2023/1545 | 0.0576 | None set | - | Name on label above 0.001 % |   |   |   |
| Pinene | III, as added or amended by (EU) 2023/1545 | 0.0046 | None set | - | Name on label above 0.001 %; peroxide value of the substance below 10 mmol/L |   |   |   |
| Rose Ketones | III, as added or amended by (EU) 2023/1545 | 0 | 0.02 | OK | Name on label above 0.001 % |   |   |   |
| Terpineol | III, as added or amended by (EU) 2023/1545 | 0.0016 | None set | - | Name on label above 0.001 % |   |   |   |
| Tetramethyl Acetyloctahydronaphthalenes | III, as added or amended by (EU) 2023/1545 | 0.0405 | None set | - | Name on label above 0.001 % |   |   |   |
| Vanillin | III, as added or amended by (EU) 2023/1545 | 0.0014 | None set | - | Name on label above 0.001 % |   |   |   |
| Methyl eugenol (trace, natural origin) | III/102 | 0 | 0.0002 | OK | Limit for other leave-on products |   |   |   |
| Diethylene glycol (trace) | III, traces in ingredients | 0.007 | 0.1 | OK | Limit applies to the ingredient: RM-1117 at 0.1 % (equal to the maximum), RM-3077 at 0.05 % |   |   |   |

**Sheet: Allergens**

| Fragrance allergens: compound and lavender oil added up |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Level = use level x declared content / 100. Sources: GA-88214-R6 (18 Aug 2026) and DV-LAV-3840-26 (2 Jul 2026). Table A1-5 of the PIF. |   |   |   |   |   |   |   |   |   |
| RM-4410 Cedar Fern 88214, % in product | 0.45 | % w/w |   |   |   |   |   |   |   |
| RM-4433 Lavender Oil 38/40, % in product | 0.1 | % w/w |   |   |   |   |   |   |   |
| Labelling threshold, leave-on product | 0.001 | % w/w (AJ-26-118) |   |   |   |   |   |   |   |
| Name for ingredient list | CAS | EC | % in compound | % in lavender oil | From compound, % in product | From lavender oil, % in product | Total, % in product | On the label? | Decided by adding both sources? |
| Acetyl Cedrene | 32388-55-9 | 251-020-3 | 5.5 |   | 0.0248 | 0 | 0.0248 | Label | - |
| Alpha-Isomethyl Ionone | 127-51-5 | 204-846-3 | 1.2 |   | 0.0054 | 0 | 0.0054 | Label | - |
| Beta-Caryophyllene | 87-44-5 | 201-746-1 | 0.1 | 3.5 | 0.0004 | 0.0035 | 0.004 | Label | - |
| Camphor | 76-22-2 | 200-945-0 |   | 0.4 | 0 | 0.0004 | 0.0004 | No | - |
| Cedrus Atlantica Oil/Extract | 92201-55-3 | 295-985-9 | 0.15 |   | 0.0007 | 0 | 0.0007 | No | - |
| Citral | 5392-40-5 | 226-394-6 | 0.08 |   | 0.0004 | 0 | 0.0004 | No | - |
| Citronellol | 106-22-9 | 203-375-0 | 0.6 |   | 0.0027 | 0 | 0.0027 | Label | - |
| Coumarin | 91-64-5 | 202-086-7 | 1.8 |   | 0.0081 | 0 | 0.0081 | Label | - |
| Eugenol | 97-53-0 | 202-589-1 | 0.12 |   | 0.0005 | 0 | 0.0005 | No | - |
| Evernia Prunastri Extract | 90028-68-5 | 289-861-3 | 0.2 |   | 0.0009 | 0 | 0.0009 | No | - |
| Geraniol | 106-24-1 | 203-377-1 | 0.2 | 0.5 | 0.0009 | 0.0005 | 0.0014 | Label | Yes |
| Geranyl Acetate | 105-87-3 | 203-341-5 | 0.05 | 0.6 | 0.0002 | 0.0006 | 0.0008 | No | - |
| Juniperus Virginiana Oil | 85085-41-2 | 285-370-3 | 7 |   | 0.0315 | 0 | 0.0315 | Label | - |
| Lavandula Oil/Extract | 90063-37-9 / 8000-28-0 | 289-995-2 |   | 100 | 0 | 0.1 | 0.1 | Label | - |
| Limonene | 5989-27-5 / 138-86-3 | 227-813-5 / 205-341-0 | 3.5 | 0.6 | 0.0158 | 0.0006 | 0.0163 | Label | - |
| Linalool | 78-70-6 | 201-134-4 | 6.2 | 33 | 0.0279 | 0.033 | 0.0609 | Label | - |
| Linalyl Acetate | 115-95-7 | 204-116-4 | 4.8 | 36 | 0.0216 | 0.036 | 0.0576 | Label | - |
| Pinene | 80-56-8 / 127-91-3 | 201-291-9 / 204-872-5 | 0.9 | 0.5 | 0.004 | 0.0005 | 0.0046 | Label | - |
| Rose Ketones | 57378-68-4 | 260-709-8 | 0.01 |   | 0 | 0 | 0 | No | - |
| Terpineol | 8000-41-7 / 98-55-5 | 232-268-1 / 202-680-6 | 0.18 | 0.8 | 0.0008 | 0.0008 | 0.0016 | Label | Yes |
| Tetramethyl Acetyloctahydronaphthalenes | 54464-57-2 | 259-174-3 | 9 |   | 0.0405 | 0 | 0.0405 | Label | - |
| Vanillin | 121-33-5 | 204-465-2 | 0.3 |   | 0.0014 | 0 | 0.0014 | Label | - |
| Number above threshold |   |   |   |   |   |   |   | 15 |   |
| Empty cell = not declared by that supplier (absent or below the supplier's reporting level). EC number for camphor is not on the Valbrune declaration; it was added here. |   |   |   |   |   |   |   |   |   |
| IFRA check, category 5C (hand cream), 51st Amendment |   |   |   |   |   |   |   |   |   |
| Material | Use level, % | IFRA maximum, % | Share of maximum | Within limit? |   |   |   |   |   |
| Cedar Fern 88214 (GA-IFRA-88214-51) | 0.45 | 2.7 | 0.1667 | OK |   |   |   |   |   |
| Lavender Oil 38/40 (DV-LAV-3840-26) | 0.1 | 5 | 0.02 | OK |   |   |   |   |   |

**Sheet: Impurity lines**

| Impurities: each supplier limit carried into the product |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Contribution = supplier limit x % of raw material in formula / 100. Source: RM Impurities sheet of the formula workbook. |   |   |   |   |   |   |
| RM code | Trade name | Impurity | Limit, mg/kg RM | Limit taken from | RM % in formula | Contribution, mg/kg product |
| RM-1117 | Glycerin 99.5% USP, vegetable | Diethylene glycol (DEG) | 1000 | TDS + CoA, USP ID test | 6 | 60 |
| RM-1117 | Glycerin 99.5% USP, vegetable | Lead (Pb) | 1 | Supplier spec | 6 | 0.06 |
| RM-1242 | Xanthan Gum FNC-HV | Lead (Pb) | 2 | Supplier spec | 0.3 | 0.006 |
| RM-1242 | Xanthan Gum FNC-HV | Arsenic (As) | 1 | Supplier spec | 0.3 | 0.003 |
| RM-1242 | Xanthan Gum FNC-HV | 2-Propanol (residual solvent) | 500 | Supplier spec | 0.3 | 1.5 |
| RM-1305 | Chelasoft GL-47 | Trisodium nitrilotriacetate (NTA) | 1000 | Impurity letter 02-2025 | 0.2 | 2 |
| RM-1305 | Chelasoft GL-47 | Lead (Pb) | 2 | Supplier spec | 0.2 | 0.004 |
| RM-2014 | Glucomul CG-80 | Nickel (Ni) | 1 | Supplier spec | 4 | 0.04 |
| RM-2014 | Glucomul CG-80 | Lead (Pb) | 1 | Supplier spec | 4 | 0.04 |
| RM-2051 | Shea Butter, refined | Lead (Pb) | 0.5 | Supplier spec | 5 | 0.025 |
| RM-2051 | Shea Butter, refined | Benzo\[a\]pyrene | 0.002 | Contaminant survey 2024 | 5 | 0.0001 |
| RM-2078 | MCT 60/40 | Nickel (Ni) | 1 | Supplier spec | 6 | 0.06 |
| RM-2078 | MCT 60/40 | Lead (Pb) | 0.5 | Supplier spec | 6 | 0.03 |
| RM-2102 | Olivane SQ (olive squalane) | Nickel (Ni) | 1 | Supplier spec | 2 | 0.02 |
| RM-2130 | GMS 40 | Nickel (Ni) | 1 | Supplier spec | 1.5 | 0.015 |
| RM-2130 | GMS 40 | Lead (Pb) | 1 | Supplier spec | 1.5 | 0.015 |
| RM-2166 | Silfluid DM-350 | Cyclotetrasiloxane (D4) | 500 | Impurity letter 11-2025 | 1 | 5 |
| RM-2166 | Silfluid DM-350 | Cyclopentasiloxane (D5) | 500 | Impurity letter 11-2025 | 1 | 5 |
| RM-2166 | Silfluid DM-350 | Cyclohexasiloxane (D6) | 500 | Impurity letter 11-2025 | 1 | 5 |
| RM-2201 | Mixed Tocopherols T-70 | Lead (Pb) | 1 | Supplier spec | 0.2 | 0.002 |
| RM-2201 | Mixed Tocopherols T-70 | Benzo\[a\]pyrene | 0.002 | Supplier spec | 0.2 | 0 |
| RM-3008 | D-Panthenol 75 W | 3-Aminopropanol | 1000 | Supplier spec | 1 | 10 |
| RM-3040 | Colloidal Oat 200M | Lead (Pb) | 0.5 | Contaminant survey 2025 | 1 | 0.005 |
| RM-3040 | Colloidal Oat 200M | Cadmium (Cd) | 0.1 | Contaminant survey 2025 | 1 | 0.001 |
| RM-3040 | Colloidal Oat 200M | Arsenic (As) | 0.2 | Contaminant survey 2025 | 1 | 0.002 |
| RM-3040 | Colloidal Oat 200M | Aflatoxin B1 | 0.002 | Contaminant survey 2025 | 1 | 0 |
| RM-3077 | Pacific Kelp Extract GW | Diethylene glycol (DEG) | 500 | CoA (each lot) | 2 | 10 |
| RM-3077 | Pacific Kelp Extract GW | Lead (Pb) | 2 | CoA (each lot) | 2 | 0.04 |
| RM-3077 | Pacific Kelp Extract GW | Arsenic (As) | 3 | CoA (each lot) | 2 | 0.06 |
| RM-3077 | Pacific Kelp Extract GW | Cadmium (Cd) | 1 | CoA (each lot) | 2 | 0.02 |
| RM-3077 | Pacific Kelp Extract GW | Mercury (Hg) | 0.1 | CoA (each lot) | 2 | 0.002 |
| RM-4002 | Presarol PE-90 | Phenol | 100 | Supplier spec | 1 | 1 |
| RM-4002 | Presarol PE-90 | Ethylene oxide | 1 | Supplier spec | 1 | 0.01 |
| RM-4002 | Presarol PE-90 | 1,4-Dioxane | 10 | Supplier spec | 1 | 0.1 |
| RM-4410 | Cedar Fern 88214 (fragrance) | Methyl eugenol | 10 | Declaration GA-88214-R6 | 0.45 | 0.045 |
| RM-5001 | Citric Acid 50% solution | Lead (Pb) | 0.5 | Food-grade spec | 0.12 | 0.0006 |

**Sheet: A4 Impurities**

| A4 Impurities: worst case in the finished product |   |   |   |   |   |
|---|---|---|---|---|---|
| Each supplier limit taken as if present at that limit and added up over raw materials. Table A4-1 of the PIF. |   |   |   |   |   |
| Impurity | Worst case, mg/kg | Worst case, % w/w | Raw materials contributing | Regulatory status | Why the trace is there |
| Lead (Pb) | 0.2276 | 0 | 11 | Prohibited, Annex II | Natural background in plant, mineral and algal raw materials |
| Arsenic (As) | 0.065 | 0 | 3 | Prohibited, Annex II | Natural background, mainly from marine algae |
| Cadmium (Cd) | 0.021 | 0 | 2 | Prohibited, Annex II | Natural background in algae and cereals |
| Mercury (Hg) | 0.002 | 0 | 1 | Prohibited, Annex II | Natural background in marine algae |
| Nickel (Ni) | 0.135 | 0 | 4 | Prohibited, Annex II | Hydrogenation catalyst residue |
| Diethylene glycol (DEG) | 70 | 0.007 | 2 | Annex III: trace in ingredients, max. 0.1 % (1,000 mg/kg) | Contaminant of glycerin; glycerin lots are tested (USP identity test). RM-1117 supplier limit equals the Annex III maximum. |
| Trisodium nitrilotriacetate (NTA) | 2 | 0.0002 | 1 | CMR, Carc. 2 (CLP); treated as prohibited | By-product of chelating agent synthesis |
| Cyclotetrasiloxane (D4) | 5 | 0.0005 | 1 | Prohibited, Annex II; REACH Annex XVII, entry 70 (0.1 %) | Residual monomer of silicone polymer |
| Cyclopentasiloxane (D5) | 5 | 0.0005 | 1 | No Annex II entry; REACH Annex XVII, entry 70 (0.1 %) | Residual monomer of silicone polymer |
| Cyclohexasiloxane (D6) | 5 | 0.0005 | 1 | No Annex II entry; REACH Annex XVII, entry 70 (0.1 %) | Residual monomer of silicone polymer |
| Phenol | 1 | 0.0001 | 1 | Prohibited, Annex II | Starting material of phenoxyethanol |
| Ethylene oxide | 0.01 | 0 | 1 | Prohibited, Annex II | Starting material of phenoxyethanol |
| 1,4-Dioxane | 0.1 | 0 | 1 | Prohibited, Annex II | By-product of ethoxylation |
| Benzo\[a\]pyrene | 0.0001 | 0 | 2 | Prohibited, Annex II | Combustion and drying residue in vegetable fats |
| Methyl eugenol | 0.045 | 0 | 1 | Annex III: max. 0.0002 % (2 mg/kg) in other leave-on products | Natural constituent of essential oils in the compound |
| Aflatoxin B1 | 0 | 0 | 1 | No entry by name; genotoxic carcinogen | Mould toxin in cereals; controlled by supplier survey |
| 3-Aminopropanol | 10 | 0.001 | 1 | No restriction identified | Starting material of panthenol |
| 2-Propanol (residual solvent) | 1.5 | 0.0001 | 1 | No restriction identified | Precipitation solvent of xanthan gum |
| Check: all lines carried over | OK |   |   |   |   |
| Status and "why the trace is there" are technical commentary, not supplier statements. All figures are supplier limits, not measurements on HC-2207. |   |   |   |   |   |

**Sheet: A6-A7 Exposure**

| A6 Exposure and A7 systemic exposure dose |   |   |   |   |
|---|---|---|---|---|
| SED = relative daily exposure x C/100 x DA/100, mg/kg bw/day. Change a blue value and every SED follows. |   |   |   |   |
| Amount applied per day | 2.16 | g/day |   |   |
| Frequency of application | 2 | per day |   |   |
| Retention factor | 1 | - |   |   |
| Skin surface area, hands | 860 | cm² |   |   |
| Relative daily exposure | 32.7 | mg/kg bw/day |   |   |
| Dermal absorption, DA | 50 | % (default for every substance) |   |   |
| Derived: product on skin per day | 2.5116 | mg/cm² per day |   |   |
| Derived: product per application | 1.2558 | mg/cm² per application |   |   |
| Derived: systemic exposure to whole product | 16.35 | mg/kg bw/day at DA |   |   |
| Source: SCCS Notes of Guidance, 12th revision (SCCS/1647/22), values as given in AJ-26-118. Relative daily exposure is used as given; it is not recalculated from 2.16 g and a body weight. |   |   |   |   |
| SED, every line of A1 except water |   |   |   |   |
| INCI name (EU) | C, % w/w | SED, unrounded | SED, mg/kg bw/day (3 s.f.) | Remark |
| Glycerin | 6.95 | 1.1363 | 1.14 |   |
| Caprylic/Capric Triglyceride | 6 | 0.981 | 0.981 |   |
| Butyrospermum Parkii Butter | 5 | 0.8175 | 0.818 |   |
| Cetearyl Alcohol | 3.2 | 0.5232 | 0.523 |   |
| Squalane | 2 | 0.327 | 0.327 |   |
| Glyceryl Stearate | 1.5 | 0.2452 | 0.245 |   |
| Dimethicone | 1 | 0.1635 | 0.164 |   |
| Avena Sativa Kernel Flour | 1 | 0.1635 | 0.164 |   |
| Phenoxyethanol | 0.9 | 0.1472 | 0.147 |   |
| Cetearyl Glucoside | 0.8 | 0.1308 | 0.131 |   |
| Panthenol | 0.75 | 0.1226 | 0.123 |   |
| Parfum | 0.45 | 0.0736 | 0.0736 | Whole compound; single allergens below |
| Xanthan Gum | 0.3 | 0.0491 | 0.0491 |   |
| Tocopherol | 0.14 | 0.0229 | 0.0229 |   |
| Ethylhexylglycerin | 0.1 | 0.0163 | 0.0164 |   |
| Lavandula Oil/Extract | 0.1 | 0.0163 | 0.0164 | Whole oil; also an allergen on the label |
| Tetrasodium Glutamate Diacetate | 0.094 | 0.0154 | 0.0154 |   |
| Helianthus Annuus Seed Oil | 0.06 | 0.0098 | 0.0098 |   |
| Citric Acid | 0.06 | 0.0098 | 0.0098 |   |
| Macrocystis Pyrifera Extract | 0.02 | 0.0033 | 0.0033 |   |
| Sodium Benzoate | 0.01 | 0.0016 | 0.0016 | As the salt |
| Potassium Sorbate | 0.004 | 0.0007 | 0.0007 | As the salt |
| SED, allergens |   |   |   |   |
| Allergen | C, % w/w (both sources) | SED, unrounded | SED, mg/kg bw/day (3 s.f.) | On the label? |
| Acetyl Cedrene | 0.0248 | 0.004 | 0.004 | Label |
| Alpha-Isomethyl Ionone | 0.0054 | 0.0009 | 0.0009 | Label |
| Beta-Caryophyllene | 0.004 | 0.0006 | 0.0006 | Label |
| Camphor | 0.0004 | 0.0001 | - | No |
| Cedrus Atlantica Oil/Extract | 0.0007 | 0.0001 | - | No |
| Citral | 0.0004 | 0.0001 | - | No |
| Citronellol | 0.0027 | 0.0004 | 0.0004 | Label |
| Coumarin | 0.0081 | 0.0013 | 0.0013 | Label |
| Eugenol | 0.0005 | 0.0001 | - | No |
| Evernia Prunastri Extract | 0.0009 | 0.0001 | - | No |
| Geraniol | 0.0014 | 0.0002 | 0.0002 | Label |
| Geranyl Acetate | 0.0008 | 0.0001 | - | No |
| Juniperus Virginiana Oil | 0.0315 | 0.0052 | 0.0052 | Label |
| Limonene | 0.0163 | 0.0027 | 0.0027 | Label |
| Linalool | 0.0609 | 0.01 | 0.01 | Label |
| Linalyl Acetate | 0.0576 | 0.0094 | 0.0094 | Label |
| Pinene | 0.0046 | 0.0007 | 0.0007 | Label |
| Rose Ketones | 0 | 0 | - | No |
| Terpineol | 0.0016 | 0.0003 | 0.0003 | Label |
| Tetramethyl Acetyloctahydronaphthalenes | 0.0405 | 0.0066 | 0.0066 | Label |
| Vanillin | 0.0014 | 0.0002 | 0.0002 | Label |
| Allergens are part of Parfum and of the lavender oil: do not add their SED to those two lines. |   |   |   |   |

**Sheet: Ingredient list**

| EU ingredient list, built from the composition and allergen sheets |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Descending order. Allergens enter only when the Allergens sheet says Label. The finished text is in cell B5. |   |   |   |   |   |   |   |   |   |
| Text | Ingredients: Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, … |   |   |   |   |   |   |   |   |
| Source | Name | % w/w | Include? | Sort key | Rank | Place | Name in order | % w/w | Text built up |
| A1 | Aqua | 69.562 | 1 | 69.562 | 1 | 1 | Aqua | 69.562 | Aqua |
| A1 | Glycerin | 6.95 | 1 | 6.95 | 2 | 2 | Glycerin | 6.95 | Aqua, Glycerin |
| A1 | Caprylic/Capric Triglyceride | 6 | 1 | 6 | 3 | 3 | Caprylic/Capric Triglyceride | 6 | Aqua, Glycerin, Caprylic/Capric Triglyceride |
| A1 | Butyrospermum Parkii Butter | 5 | 1 | 5 | 4 | 4 | Butyrospermum Parkii Butter | 5 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter |
| A1 | Cetearyl Alcohol | 3.2 | 1 | 3.2 | 5 | 5 | Cetearyl Alcohol | 3.2 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol |
| A1 | Squalane | 2 | 1 | 2 | 6 | 6 | Squalane | 2 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane |
| A1 | Glyceryl Stearate | 1.5 | 1 | 1.5 | 7 | 7 | Glyceryl Stearate | 1.5 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate |
| A1 | Dimethicone | 1 | 1 | 1 | 8 | 8 | Dimethicone | 1 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone |
| A1 | Avena Sativa Kernel Flour | 1 | 1 | 1 | 9 | 9 | Avena Sativa Kernel Flour | 1 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour |
| A1 | Phenoxyethanol | 0.9 | 1 | 0.9 | 10 | 10 | Phenoxyethanol | 0.9 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol |
| A1 | Cetearyl Glucoside | 0.8 | 1 | 0.8 | 11 | 11 | Cetearyl Glucoside | 0.8 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside |
| A1 | Panthenol | 0.75 | 1 | 0.75 | 12 | 12 | Panthenol | 0.75 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol |
| A1 | Parfum | 0.45 | 1 | 0.45 | 13 | 13 | Parfum | 0.45 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum |
| A1 | Xanthan Gum | 0.3 | 1 | 0.3 | 14 | 14 | Xanthan Gum | 0.3 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum |
| A1 | Tocopherol | 0.14 | 1 | 0.14 | 15 | 15 | Tocopherol | 0.14 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol |
| A1 | Ethylhexylglycerin | 0.1 | 1 | 0.1 | 16 | 16 | Ethylhexylglycerin | 0.1 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin |
| A1 | Lavandula Oil/Extract | 0.1 | 1 | 0.1 | 17 | 17 | Lavandula Oil/Extract | 0.1 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract |
| A1 | Tetrasodium Glutamate Diacetate | 0.094 | 1 | 0.094 | 18 | 18 | Tetrasodium Glutamate Diacetate | 0.094 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| A1 | Helianthus Annuus Seed Oil | 0.06 | 1 | 0.06 | 20 | 19 | Linalool | 0.0609 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| A1 | Citric Acid | 0.06 | 1 | 0.06 | 21 | 20 | Helianthus Annuus Seed Oil | 0.06 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| A1 | Macrocystis Pyrifera Extract | 0.02 | 1 | 0.02 | 26 | 21 | Citric Acid | 0.06 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| A1 | Sodium Benzoate | 0.01 | 1 | 0.01 | 28 | 22 | Linalyl Acetate | 0.0576 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| A1 | Potassium Sorbate | 0.004 | 1 | 0.004 | 32 | 23 | Tetramethyl Acetyloctahydronaphthalenes | 0.0405 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Acetyl Cedrene | 0.0248 | 1 | 0.0247 | 25 | 24 | Juniperus Virginiana Oil | 0.0315 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Alpha-Isomethyl Ionone | 0.0054 | 1 | 0.0054 | 30 | 25 | Acetyl Cedrene | 0.0248 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Beta-Caryophyllene | 0.004 | 1 | 0.0039 | 33 | 26 | Macrocystis Pyrifera Extract | 0.02 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Camphor | 0.0004 | 0 | -34 | 38 | 27 | Limonene | 0.0163 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Cedrus Atlantica Oil/Extract | 0.0007 | 0 | -35 | 39 | 28 | Sodium Benzoate | 0.01 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Citral | 0.0004 | 0 | -36 | 40 | 29 | Coumarin | 0.0081 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Citronellol | 0.0027 | 1 | 0.0027 | 34 | 30 | Alpha-Isomethyl Ionone | 0.0054 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Coumarin | 0.0081 | 1 | 0.0081 | 29 | 31 | Pinene | 0.0046 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Eugenol | 0.0005 | 0 | -39 | 41 | 32 | Potassium Sorbate | 0.004 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Evernia Prunastri Extract | 0.0009 | 0 | -40 | 42 | 33 | Beta-Caryophyllene | 0.004 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Geraniol | 0.0014 | 1 | 0.0014 | 36 | 34 | Citronellol | 0.0027 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Geranyl Acetate | 0.0008 | 0 | -42 | 43 | 35 | Terpineol | 0.0016 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Juniperus Virginiana Oil | 0.0315 | 1 | 0.0315 | 24 | 36 | Geraniol | 0.0014 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Limonene | 0.0163 | 1 | 0.0163 | 27 | 37 | Vanillin | 0.0014 | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Linalool | 0.0609 | 1 | 0.0609 | 19 | 38 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Linalyl Acetate | 0.0576 | 1 | 0.0576 | 22 | 39 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Pinene | 0.0046 | 1 | 0.0045 | 31 | 40 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Rose Ketones | 0 | 0 | -48 | 44 | 41 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Terpineol | 0.0016 | 1 | 0.0016 | 35 | 42 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Tetramethyl Acetyloctahydronaphthalenes | 0.0405 | 1 | 0.0405 | 23 | 43 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |
| Allergens | Vanillin | 0.0014 | 1 | 0.0013 | 37 | 44 |   |   | Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium … |

**Sheet: A9 Complaints**

| A9 Undesirable effects: US sales and cases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: Tidewrack Product Info Sheet, 9 October 2026, section 5. Table A9-1 of the PIF. |   |   |   |   |   |   |   |   |
| Period | Units sold | Skin-related cases | Itching / redness | Stinging on cracked skin | Rash | Serious | Cases per million units | Types add up to cases? |
| Sep - Dec 2023 | 38400 | 2 | 1 | 1 | 0 | 0 | 52.0833 | OK |
| 2024 | 121900 | 6 | 4 | 1 | 1 | 0 | 49.2207 | OK |
| 2025 | 148250 | 7 | 4 | 2 | 1 | 0 | 47.2175 | OK |
| Jan - 30 Sep 2026 | 104050 | 4 | 2 | 1 | 1 | 0 | 38.4431 | OK |
| Total | 412600 | 19 | 11 | 5 | 3 | 0 | 46.0494 | OK |
| Cases per million units |   | 46.0494 | 26.6602 | 12.1183 | 7.271 | 0 |   |   |

## PIF\_HC-2207\_Tidewrack\_Lavender\_Cedar\_Hand\_Cream.docx

[Open the file](output/PIF_HC-2207_Tidewrack_Lavender_Cedar_Hand_Cream.docx) · Word document, 101 KB

Tidewrack Lavender & Cedar Hand Cream, 75 mL

Regulation (EC) No 1223/2009, Article 11 and Annex I

| **Product**            | Tidewrack Lavender & Cedar Hand Cream, leave-on, 75 mL tube                           |
|------------------------|---------------------------------------------------------------------------------------|
| **Formula**            | Sehome Laboratories HC-2207 Rev 4, effective 11 March 2025                            |
| **Brand owner**        | Tidewrack Body Co., 1109 Commercial Avenue, Anacortes, WA 98221, USA                  |
| **Manufacturer**       | Sehome Laboratories, Inc., 2480 Irongate Parkway, Bellingham, WA 98226, USA           |
| **Responsible Person** | Havenlicht Compliance B.V., Scheepmakershaven 214, 3011 VC Rotterdam, The Netherlands |
| **Safety assessor**    | Agnieszka Jensen, PharmD, ERT; reference AJ-26-118                                    |
| **Version**            | 1.0, 16 October 2026                                                                  |
| **Calculations**       | HC-2207_PIF_Calculations.xlsx, version 1.0                                            |

Section A8 and Part 2B are left open for the safety assessor. The product may be placed on the Union market only once they are completed and signed.

**Contents**

[**Part 1. Product description [2](#part-1.-product-description)**](#part-1.-product-description)

> [Identity [2](#identity)](#identity)
>
> [EU ingredient list [2](#eu-ingredient-list)](#eu-ingredient-list)
>
> [Durability marking [2](#durability-marking)](#durability-marking)
>
> [EU label text [3](#eu-label-text)](#eu-label-text)
>
> [Link between file and product [3](#link-between-file-and-product)](#link-between-file-and-product)

[**Part 2A. Cosmetic product safety information [4](#part-2a.-cosmetic-product-safety-information)**](#part-2a.-cosmetic-product-safety-information)

> [A1. Quantitative and qualitative composition [4](#a1.-quantitative-and-qualitative-composition)](#a1.-quantitative-and-qualitative-composition)
>
> [A2. Physical and chemical characteristics and stability [7](#a2.-physical-and-chemical-characteristics-and-stability)](#a2.-physical-and-chemical-characteristics-and-stability)
>
> [A3. Microbiological quality [8](#a3.-microbiological-quality)](#a3.-microbiological-quality)
>
> [A4. Impurities, traces and packaging material [9](#a4.-impurities-traces-and-packaging-material)](#a4.-impurities-traces-and-packaging-material)
>
> [A5. Normal and reasonably foreseeable use [10](#a5.-normal-and-reasonably-foreseeable-use)](#a5.-normal-and-reasonably-foreseeable-use)
>
> [A6. Exposure to the cosmetic product [11](#a6.-exposure-to-the-cosmetic-product)](#a6.-exposure-to-the-cosmetic-product)
>
> [A7. Exposure to the substances [12](#a7.-exposure-to-the-substances)](#a7.-exposure-to-the-substances)
>
> [A8. Toxicological profile of the substances [13](#a8.-toxicological-profile-of-the-substances)](#a8.-toxicological-profile-of-the-substances)
>
> [A9. Undesirable effects and serious undesirable effects [14](#a9.-undesirable-effects-and-serious-undesirable-effects)](#a9.-undesirable-effects-and-serious-undesirable-effects)
>
> [A10. Information on the cosmetic product [14](#a10.-information-on-the-cosmetic-product)](#a10.-information-on-the-cosmetic-product)

[**Part 2B. Cosmetic product safety assessment [15](#part-2b.-cosmetic-product-safety-assessment)**](#part-2b.-cosmetic-product-safety-assessment)

> [B1. Assessment conclusion [15](#b1.-assessment-conclusion)](#b1.-assessment-conclusion)
>
> [B2. Labelled warnings and instructions of use [15](#b2.-labelled-warnings-and-instructions-of-use)](#b2.-labelled-warnings-and-instructions-of-use)
>
> [B3. Reasoning [15](#b3.-reasoning)](#b3.-reasoning)
>
> [B4. Assessor’s credentials and approval of Part B [15](#b4.-assessors-credentials-and-approval-of-part-b)](#b4.-assessors-credentials-and-approval-of-part-b)

[**Part 3. Method of manufacture and GMP [16](#part-3.-method-of-manufacture-and-gmp)**](#part-3.-method-of-manufacture-and-gmp)

> [Method of manufacture [16](#method-of-manufacture)](#method-of-manufacture)
>
> [Statement of compliance with good manufacturing practice [16](#statement-of-compliance-with-good-manufacturing-practice)](#statement-of-compliance-with-good-manufacturing-practice)

[**Part 4. Proof of the effects claimed [17](#part-4.-proof-of-the-effects-claimed)**](#part-4.-proof-of-the-effects-claimed)

> [Claim by claim [17](#claim-by-claim)](#claim-by-claim)
>
> [Check against the common criteria [18](#check-against-the-common-criteria)](#check-against-the-common-criteria)

[**Part 5. Data on animal testing [19](#part-5.-data-on-animal-testing)**](#part-5.-data-on-animal-testing)

> [Finished product [19](#finished-product)](#finished-product)
>
> [Raw materials [19](#raw-materials)](#raw-materials)

[**Annex. Index of supporting documents [21](#annex.-index-of-supporting-documents)**](#annex.-index-of-supporting-documents)

#### Part 1. Product description

Article 11(2)(a).

##### Identity

Table 1-1. Product identity

| **Name on pack**                | Tidewrack Lavender & Cedar Hand Cream                                                                                                                                                                                                                 |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Item and formula references** | TW-HC-075-EU (Tidewrack); HC-2207 Rev 4 (Sehome)                                                                                                                                                                                                      |
| **EAN**                         | 0850047316228, as listed by Tidewrack; check digit to be confirmed before printing                                                                                                                                                                    |
| **Function and type**           | Hand cream, skin care, leave-on. Oil-in-water emulsion. One shade, one scent                                                                                                                                                                          |
| **Presentation**                | 75 mL PE/EVOH/PE tube with polypropylene flip-top cap (PKG-T75-04), no carton, 12 per shipper; fill target 73.5 g                                                                                                                                     |
| **Intended users**              | Adults, general public. Not marketed for children under 3 or for medical use                                                                                                                                                                          |
| **Country of origin**           | USA                                                                                                                                                                                                                                                   |
| **Markets**                     | USA since September 2023. First EU market: the Netherlands; Germany and Denmark planned for 2027                                                                                                                                                      |
| **Responsible Person**          | Havenlicht Compliance B.V., Scheepmakershaven 214, 3011 VC Rotterdam, The Netherlands. Contact: Samantha Huang. This file is kept at that address, for 10 years after the last batch is placed on the market. Havenlicht makes the CPNP notification. |

Source: Tidewrack Product Info Sheet, 9 October 2026; MFS-2207 v4; HC-2207 Rev 4.

##### EU ingredient list

Final list for the tube. Names are EU nomenclature, in descending order of weight. Fragrance allergens above 0.001 % are included.

| Ingredients: Aqua, Glycerin, Caprylic/Capric Triglyceride, Butyrospermum Parkii Butter, Cetearyl Alcohol, Squalane, Glyceryl Stearate, Dimethicone, Avena Sativa Kernel Flour, Phenoxyethanol, Cetearyl Glucoside, Panthenol, Parfum, Xanthan Gum, Tocopherol, Ethylhexylglycerin, Lavandula Oil/Extract, Tetrasodium Glutamate Diacetate, Linalool, Helianthus Annuus Seed Oil, Citric Acid, Linalyl Acetate, Tetramethyl Acetyloctahydronaphthalenes, Juniperus Virginiana Oil, Acetyl Cedrene, Macrocystis Pyrifera Extract, Limonene, Sodium Benzoate, Coumarin, Alpha-Isomethyl Ionone, Pinene, Potassium Sorbate, Beta-Caryophyllene, Citronellol, Terpineol, Geraniol, Vanillin. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Source: HC-2207_PIF_Calculations.xlsx, sheet Ingredient list (from HC-2207 Rev 4, GA-88214-R6 and DV-LAV-3840-26). 37 names: 23 composition lines and 14 allergens contained in the fragrance and the lavender oil.

Lavandula Oil/Extract is the name that Annex III prescribes for the lavender oil. It replaces Lavandula Angustifolia (Lavender) Oil and is not repeated.

##### Durability marking

[TABLE]

Source: STB-2207-F v1.0; MIC-26-0417 v1.0.

##### EU label text

Table 1-2. Tube text, English master (Havenlicht supplies the translations)

| **Element**                       | **Text on the tube**                                                                                                                              | **Art. 19(1)** |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **Front**                         | TIDEWRACK Lavender & Cedar Hand Cream \| Moisturises for 24 hours \| 75 mL                                                                        | (b), (f)       |
| **Back**                          | Rich cream for dry, hard-working hands, with shea butter and Pacific kelp extract. Absorbs quickly, with no greasy feel. Dermatologically tested. | \(f\)          |
| **Directions**                    | Massage a small amount into clean hands as often as needed.                                                                                       | \(d\)          |
| **Cautions**                      | For external use only. Avoid contact with eyes. Do not use on broken skin. If irritation occurs, stop using. Keep out of reach of children.       | \(d\)          |
| **Ingredients**                   | As in the box above                                                                                                                               | \(g\)          |
| **Responsible Person and origin** | Havenlicht Compliance B.V., Scheepmakershaven 214, 3011 VC Rotterdam, NL. Made in USA.                                                            | \(a\)          |
| **Durability**                    | Open-jar symbol, 12M                                                                                                                              | \(c\)          |
| **Batch code**                    | On crimp                                                                                                                                          | \(e\)          |

Source: Tidewrack Product Info Sheet, 9 October 2026, section 2; ingredients and durability from this file.

The cautions are the text proposed by Tidewrack. The safety assessor decides the final warnings in Part 2B, section B2.

##### Link between file and product

The formula reference, the item reference and the five-character batch code on the tube crimp link each tube to this file. The quantities of Rev 4 are identical to those of Rev 3, the version used for the stability and microbiology batches. Rev 4 only added a second trade name for RM-2102.

#### Part 2A. Cosmetic product safety information

Annex I, Part A. The numbering A1 to A10 follows the Annex.

##### A1. Quantitative and qualitative composition

Table A1-1. Raw materials

| **Code**  | **Trade name**                | **Supplier**              | **Origin**                                     | **% w/w**  |
|-----------|-------------------------------|---------------------------|------------------------------------------------|------------|
| RM-1001   | Purified Water USP            | In-house RO/DI            | Municipal / RO-DI                              | 68.13      |
| RM-1117   | Glycerin 99.5% USP, vegetable | Palouse Oleochemicals     | Vegetable (rapeseed), Canada                   | 6.00       |
| RM-1242   | Xanthan Gum FNC-HV            | Marlin Hydrocolloids      | Fermentation (maize glucose), USA              | 0.30       |
| RM-1305   | Chelasoft GL-47               | Verdane Specialties       | Plant-based / synthetic, Germany               | 0.20       |
| RM-2014   | Glucomul CG-80                | Verdane Specialties       | Vegetable (coconut, palm RSPO MB), Germany     | 4.00       |
| RM-2051   | Shea Butter, refined          | Sahel Lipids Trading      | Vegetable, Ghana                               | 5.00       |
| RM-2078   | MCT 60/40                     | Palouse Oleochemicals     | Vegetable (coconut), Malaysia                  | 6.00       |
| RM-2102   | Olivane SQ (olive squalane)   | Iberoliva Derivados       | Vegetable (olive), Spain                       | 2.00       |
| RM-2130   | GMS 40                        | Palouse Oleochemicals     | Vegetable (palm RSPO MB), Malaysia             | 1.50       |
| RM-2166   | Silfluid DM-350               | Corbel Silicones          | Synthetic, USA                                 | 1.00       |
| RM-2201   | Mixed Tocopherols T-70        | Iberoliva Derivados       | Vegetable (sunflower, non-GMO), Spain          | 0.20       |
| RM-3008   | D-Panthenol 75 W              | Verdane Specialties       | Synthetic, Germany                             | 1.00       |
| RM-3040   | Colloidal Oat 200M            | Red River Oat Ingredients | Vegetable (oat), Manitoba                      | 1.00       |
| RM-3077   | Pacific Kelp Extract GW       | Hecate Strait Botanicals  | Marine algae, hand-harvested, British Columbia | 2.00       |
| RM-4002   | Presarol PE-90                | Verdane Specialties       | Synthetic, Germany                             | 1.00       |
| RM-4410   | Cedar Fern 88214              | Grasmere Aromatics        | Mixture, USA                                   | 0.45       |
| RM-4433   | Lavender Oil 38/40            | Distillerie Valbrune      | Steam-distilled flowering tops, France         | 0.10       |
| RM-5001   | Citric Acid 50% solution      | In-house (PRP-014)        | Fermentation, USA                              | 0.12       |
| **Total** |                               |                           |                                                | **100.00** |

Source: HC-2207_Formula_and_RM_Data.xlsx, sheets Master Formula (Rev 4) and RM Statements.

Table A1-2. Composition, one line per INCI name

[TABLE]

Source: HC-2207_PIF_Calculations.xlsx, sheet A1 Composition (from HC-2207 Rev 4 and supplier composition statements, typical content).

- Aqua includes 1.432 % water brought in by RM-1117, RM-1305, RM-3008, RM-3077 and RM-5001.

- Sodium benzoate and potassium sorbate enter only with the kelp extract (RM-3077).

- Suppliers confirm that no nanomaterials are present and no CMR substances are intentionally added. The raw materials are not derived from TSE/BSE risk material.

- The formula contains no colourants and no UV filters. The titanium dioxide in the tube is in its outer layer only.

- The full fragrance formula is confidential. Grasmere discloses it to the safety assessor on request, quoting Cedar Fern 88214.

###### Regulatory status

Table A1-3. Preservatives with an entry in Annex V

| **Substance**     | **Annex V entry**            | **Level as added, %** | **Level as regulated, %** | **Limit, %** | **Within limit** |
|-------------------|------------------------------|-----------------------|---------------------------|--------------|------------------|
| Phenoxyethanol    | 29, as phenoxyethanol        | 0.900                 | 0.900                     | 1.0          | Yes              |
| Sodium Benzoate   | 1, as benzoic acid, leave-on | 0.010                 | 0.00847                   | 0.5          | Yes              |
| Potassium Sorbate | 4, as sorbic acid            | 0.004                 | 0.00299                   | 0.6          | Yes              |

Source: HC-2207_PIF_Calculations.xlsx, sheet Annex III and V. Acid conversion by molar mass: benzoic acid 122.12 / sodium benzoate 144.11; sorbic acid 112.13 / potassium sorbate 150.22.

At the top of the supplier range for RM-4002 (90.5 %), phenoxyethanol would reach 0.905 %, still within 1.0 %.

Table A1-4. Substances with an entry in Annex III

| **Substance**                           | **Entry**                        | **Limit or condition**                                                                                     | **Level in product, %** |
|-----------------------------------------|----------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------|
| Acetyl Cedrene                          | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.02475                 |
| Alpha-Isomethyl Ionone                  | Annex III, entry 90              | Label above 0.001 %                                                                                        | 0.0054                  |
| Beta-Caryophyllene                      | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.00395                 |
| Camphor                                 | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.0004                  |
| Cedrus Atlantica Oil/Extract            | Annex III, (EU) 2023/1545        | Label above 0.001 %. Peroxide value of the substance below 10 mmol/L                                       | 0.000675                |
| Citral                                  | Annex III, entry 70              | Label above 0.001 %                                                                                        | 0.00036                 |
| Citronellol                             | Annex III, entry 86              | Label above 0.001 %                                                                                        | 0.0027                  |
| Coumarin                                | Annex III, entry 77              | Label above 0.001 %                                                                                        | 0.0081                  |
| Eugenol                                 | Annex III, entry 71              | Label above 0.001 %                                                                                        | 0.00054                 |
| Evernia Prunastri Extract               | Annex III, entry 91              | Label above 0.001 %. Atranol and chloroatranol prohibited (Annex II): not detected, LOD 1 mg/kg of extract | 0.0009                  |
| Geraniol                                | Annex III, entry 78              | Label above 0.001 %                                                                                        | 0.0014                  |
| Geranyl Acetate                         | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.000825                |
| Juniperus Virginiana Oil                | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.0315                  |
| Lavandula Oil/Extract                   | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.1                     |
| Limonene                                | Annex III, entry 88              | Label above 0.001 %. Peroxide value of the substance below 20 mmol/L                                       | 0.01635                 |
| Linalool                                | Annex III, entry 84              | Label above 0.001 %                                                                                        | 0.0609                  |
| Linalyl Acetate                         | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.0576                  |
| Pinene                                  | Annex III, (EU) 2023/1545        | Label above 0.001 %. Peroxide value of the substance below 10 mmol/L                                       | 0.00455                 |
| Rose Ketones                            | Annex III, (EU) 2023/1545        | Max. 0.02 %. Label above 0.001 %                                                                           | 0.000045                |
| Terpineol                               | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.00161                 |
| Tetramethyl Acetyloctahydronaphthalenes | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.0405                  |
| Vanillin                                | Annex III, (EU) 2023/1545        | Label above 0.001 %                                                                                        | 0.00135                 |
| Methyl eugenol (trace, natural origin)  | Annex III, entry 102             | Max. 0.0002 % in other leave-on products                                                                   | 0.0000045               |
| Diethylene glycol (trace)               | Annex III, traces in ingredients | Max. 0.1 % in the ingredient. Supplier limits: RM-1117 0.1 %, RM-3077 0.05 %                               | 0.007                   |

Source: HC-2207_PIF_Calculations.xlsx, sheet Annex III and V (levels from GA-88214-R6, DV-LAV-3840-26 and supplier impurity limits).

Every stated maximum is met. Two points remain open:

- The Annex III and V limits in these two tables are to be confirmed against the consolidated text of 1 September 2026, which is not among the supporting documents.

- The peroxide-value conditions apply to the substance, not to the cream. Neither fragrance declaration states a peroxide value, so compliance with them is not yet documented.

###### Fragrance allergens

The product is leave-on, so the labelling threshold is 0.001 %. The use levels are 0.45 % for Cedar Fern 88214 and 0.10 % for lavender oil 38/40. An allergen present in both is added up before the comparison.

Table A1-5. Declared allergens, labelled or not

[TABLE]

Source: HC-2207_PIF_Calculations.xlsx, sheet Allergens (from GA-88214-R6, 18 August 2026, and DV-LAV-3840-26, 2 July 2026). A dash means not declared by that supplier. The EC number of camphor was added here.

- Fifteen names are above the threshold: the lavender oil itself and 14 others.

- Geraniol and terpineol pass the threshold only when both sources are added.

- Evernia Prunastri Extract (0.0009 %) and Geranyl Acetate (0.000825 %) are the closest below it. The lavender figures are typical values, so a change in either supplier declaration calls for a new check.

Table A1-6. IFRA use levels, 51st Amendment, category 5C (hand cream)

| **Material**       | **Document**     | **Use level, %** | **Maximum, %** | **Within limit** |
|--------------------|------------------|------------------|----------------|------------------|
| Cedar Fern 88214   | GA-IFRA-88214-51 | 0.45             | 2.70           | Yes              |
| Lavender oil 38/40 | DV-LAV-3840-26   | 0.10             | 5.0            | Yes              |

Source: GA-IFRA-88214-51, 18 August 2026; DV-LAV-3840-26, 2 July 2026.

##### A2. Physical and chemical characteristics and stability

Table A2-1. Finished product: specification and results

| **Test**                                                | **Limit (FPS-2207)**                                  | **At release, three pilot batches** | **Commercial batches, 2026**   |
|---------------------------------------------------------|-------------------------------------------------------|-------------------------------------|--------------------------------|
| Appearance                                              | Smooth, off-white cream, free of lumps and separation | Standard                            | Not reported; batches released |
| Odour                                                   | Lavender, cedarwood; matches standard                 | Standard                            | Not reported; batches released |
| pH (10 % in water, 25 °C)                               | 5.0 - 5.8                                             | 5.44 / 5.47 / 5.42                  | 5.40 - 5.46                    |
| Viscosity, mPa·s (Brookfield RVT, sp. 6, 10 rpm, 25 °C) | 28,000 - 42,000                                       | 34,900 / 36,200 / 34,400            | 33,800 - 35,900                |
| Density at 25 °C, g/mL                                  | 0.96 - 1.00                                           | 0.98 (mean)                         | 0.98                           |
| Phenoxyethanol, % (HPLC)                                | 0.81 - 0.99                                           | 0.90 / 0.90 / 0.91                  | 0.89 - 0.91                    |
| Water activity                                          | No limit set                                          | 0.96                                | Not tested                     |
| Microbial limits                                        | Meets ISO 17516                                       | Complies                            | Complies                       |

Source: STB-2207-F v1.0; MIC-26-0417 v1.0 (water activity); MFS-2207 v4 (batches 6C021, 6E008, 6H017).

Chemical identity and content of the raw materials are in tables A1-1 and A1-2, their impurity limits in A4. Supplier specifications and safety data sheets are not reproduced in this file; Sehome Laboratories can provide them.

###### Stability of the finished product

Three pilot batches of 200 kg in the commercial tube were stored from 14 February 2023 under protocol STP-031. The tables give the range over the three batches.

Table A2-2. Long-term storage, 25 °C / 60 % RH

| **Months** | **pH**      | **Viscosity, mPa·s** | **Phenoxyethanol, %** | **Appearance and odour** |
|------------|-------------|----------------------|-----------------------|--------------------------|
| Limit      | 5.0 - 5.8   | 28,000 - 42,000      | 0.81 - 0.99           | Standard                 |
| 0          | 5.42 - 5.47 | 34,400 - 36,200      | 0.90 - 0.91           | Standard                 |
| 3          | 5.41 - 5.46 | 34,400 - 36,200      | 0.90 - 0.91           | Complies                 |
| 6          | 5.39 - 5.44 | 34,300 - 35,400      | 0.90 - 0.91           | Complies                 |
| 9          | 5.38 - 5.43 | 33,400 - 35,200      | 0.89 - 0.90           | Complies                 |
| 12         | 5.36 - 5.41 | 33,400 - 35,200      | 0.89 - 0.90           | Complies                 |
| 18         | 5.33 - 5.38 | 32,900 - 34,000      | 0.89 - 0.90           | Complies                 |
| 24         | 5.29 - 5.34 | 32,500 - 33,600      | 0.88 - 0.89           | Complies                 |
| 30         | 5.26 - 5.31 | 31,300 - 33,100      | 0.88 - 0.89           | Complies                 |
| 36         | 5.22 - 5.27 | 30,900 - 32,700      | 0.87 - 0.88           | Complies                 |

Source: STB-2207-F v1.0, section 2.

Table A2-3. Accelerated storage, 40 °C / 75 % RH

| **Months** | **pH**      | **Viscosity, mPa·s** | **Phenoxyethanol, %** | **Appearance and odour** |
|------------|-------------|----------------------|-----------------------|--------------------------|
| Limit      | 5.0 - 5.8   | 28,000 - 42,000      | 0.81 - 0.99           | Standard                 |
| 0          | 5.42 - 5.47 | 34,400 - 36,200      | 0.90 - 0.91           | Standard                 |
| 1          | 5.38 - 5.43 | 33,800 - 35,600      | 0.89 - 0.90           | Complies                 |
| 2          | 5.35 - 5.40 | 33,200 - 34,300      | 0.89 - 0.90           | Complies                 |
| 3          | 5.31 - 5.36 | 32,000 - 33,800      | 0.88 - 0.89           | Complies                 |
| 6          | 5.20 - 5.25 | 30,100 - 31,900      | 0.86 - 0.87           | Complies                 |

Source: STB-2207-F v1.0, section 3.

Table A2-4. Stress tests, all three batches

| **Test**        | **Conditions**                      | **Result**                                          |
|-----------------|-------------------------------------|-----------------------------------------------------|
| Low temperature | 5 °C, 12 months                     | Complies; no graininess from shea butter            |
| Freeze / thaw   | 5 cycles, -10 °C / 25 °C, 24 h each | Complies; no separation; viscosity change under 6 % |
| Centrifuge      | 3,000 rpm, 30 min, 25 °C            | No separation                                       |
| Light           | Xenon arc, ICH Q1B option 2         | In tube: no change. In glass: slight yellowing      |
| Transport       | ISTA 3A, filled shippers            | No leakers (0 of 144)                               |

Source: STB-2207-F v1.0, section 4.

All results stay within specification. Over 36 months the pH falls by 0.20, viscosity by about 10 % and phenoxyethanol by 0.03 percentage points. The lavender top note fades very slightly after 6 months at 40 °C and still matches the standard. The 18-month pull of S23-013 was tested 9 days late, within the 14-day window of the protocol.

##### A3. Microbiological quality

Table A3-1. Microbiological quality against ISO 17516 (category: other products)

| **Test**                                            | **Limit**          | **At release, March 2023** | **After 36 months at 25 °C** |
|-----------------------------------------------------|--------------------|----------------------------|------------------------------|
| Total aerobic mesophilic count plus yeast and mould | Max. 1 x 10³ CFU/g | \<10 / \<10 / \<10         | \<10 / \<10 / \<10           |
| *Escherichia coli*                                  | Absent in 1 g      | Absent                     | Absent                       |
| *Pseudomonas aeruginosa*                            | Absent in 1 g      | Absent                     | Absent                       |
| *Staphylococcus aureus*                             | Absent in 1 g      | Absent                     | Absent                       |
| *Candida albicans*                                  | Absent in 1 g      | Absent                     | Absent                       |

Source: MIC-26-0417 v1.0, section 1 (batches S23-011 / -012 / -013; ISO 21149, 16212, 22718, 21150, 22717, 18416).

The water activity is 0.96, so the product is not microbiologically low-risk under ISO 29621 and was challenge-tested.

Table A3-2. Preservation efficacy, ISO 11930:2019, log₁₀ reduction at day 7 / 14 / 28

| **Organism**                 | **At release, March 2023** | **After 36 months, March 2026** | **Criterion A** |
|------------------------------|----------------------------|---------------------------------|-----------------|
| *P. aeruginosa* ATCC 9027    | \>4.6 / \>4.6 / \>4.6      | \>4.6 / \>4.6 / \>4.6           | ≥3 / ≥3 / ≥3    |
| *S. aureus* ATCC 6538        | \>4.5 / \>4.5 / \>4.5      | 4.1 / \>4.5 / \>4.5             | ≥3 / ≥3 / ≥3    |
| *E. coli* ATCC 8739          | \>4.7 / \>4.7 / \>4.7      | \>4.7 / \>4.7 / \>4.7           | ≥3 / ≥3 / ≥3    |
| *C. albicans* ATCC 10231     | 2.6 / \>4.4 / \>4.4        | 2.2 / 3.9 / \>4.4               | ≥1 / ≥1 / ≥1    |
| *A. brasiliensis* ATCC 16404 | 0.8 / 1.4 / 2.3            | 0.6 / 1.2 / 1.9                 | \- / ≥0 / ≥1    |

Source: MIC-26-0417 v1.0, section 2 (batch S23-011). Criterion A also requires no increase between readings from day 14.

Criterion A is met at release and after 36 months.

Table A3-3. Simulated in-use test, 12 months (MTP-019)

| **Months after opening**                | **0**    | **3**    | **6**    | **9**    | **12**   |
|-----------------------------------------|----------|----------|----------|----------|----------|
| Total count, highest of 10 tubes, CFU/g | \<10     | \<10     | 20       | 10       | 30       |
| Specified organisms                     | Absent   | Absent   | Absent   | Absent   | Absent   |
| pH, mean                                | 5.44     | 5.43     | 5.42     | 5.40     | 5.39     |
| Phenoxyethanol, %, mean                 | 0.90     | 0.90     | 0.89     | 0.89     | 0.89     |
| Appearance and odour                    | Standard | Complies | Complies | Complies | Complies |

Source: MIC-26-0417 v1.0, section 3 (batch S23-011; 10 tubes, dispensed by hand twice daily on working days, 25 - 30 °C, 70 - 80 % RH).

###### What the data support

- **Minimum durability: 36 months**, unopened in the commercial tube, below 25 °C and protected from freezing.

- **Period after opening: 12 months.**

- **On the pack: the period after opening** (open-jar symbol, 12M), because the minimum durability is longer than 30 months.

The challenge and in-use tests were run on one batch, S23-011. The in-use test started from product with a release pH of 5.44; no in-use test was run on product already stored for 36 months. The challenge test at 36 months covers preservation at that age.

##### A4. Impurities, traces and packaging material

Worst case: every supplier limit is taken as if the impurity were present at that limit, then added up over the raw materials. These are limits, not measurements on the cream.

Table A4-1. Impurities, worst case in the finished product

[TABLE]

Source: HC-2207_PIF_Calculations.xlsx, sheets Impurity lines and A4 Impurities (from HC-2207_Formula_and_RM_Data.xlsx, sheet RM Impurities). The status and origin column is technical commentary, not a supplier statement.

- Prohibited substances appear only as traces from raw materials. Article 17 allows them only where technically unavoidable. The supplier limits above are the only evidence on file.

- Diethylene glycol in RM-1117 is specified at 1,000 mg/kg, which equals the Annex III maximum for ingredients. It leaves no margin.

- Pesticide residues: the suppliers of RM-2051, RM-2201, RM-3040, RM-3077 and RM-4433 confirm compliance with Regulation (EC) 396/2005.

- Fragrance: no butylphenyl methylpropional, HICC or phthalates. Methyl eugenol was not detected in the lavender oil (LOD 1 mg/kg).

Table A4-2. Packaging material

| **Point**                     | **Finding**                                                                                                                                  |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Sleeve**                    | LDPE / EVOH / LDPE co-extruded; white masterbatch (TiO₂) in the outer layer only                                                             |
| **Shoulder and cap**          | HDPE shoulder; polypropylene flip-top cap                                                                                                    |
| **Product-contact layer**     | LDPE, HDPE and PP comply with Regulation (EU) 10/2011. Overall migration 3.1 mg/dm² (limit 10 mg/dm²; 10 % and 95 % ethanol, 10 days, 40 °C) |
| **Substances**                | No bisphenols, phthalates or PFAS used. Sum of Pb, Cd, Hg and Cr(VI) under 100 mg/kg (Regulation (EU) 2025/40, Art. 5)                       |
| **Weight loss (limit 3.0 %)** | 0.9 % after 36 months at 25 °C; 1.4 % after 6 months at 40 °C                                                                                |
| **Compatibility**             | No delamination, stress cracking, staining or packaging odour. Cap torque and hinge comply                                                   |

Source: STB-2207-F v1.0, section 5, including the Orvane Tubes LLC statement PKG-T75-04, 22 January 2026.

##### A5. Normal and reasonably foreseeable use

Table A5-1. Use of the product

| **Point**                               | **Description**                                                                                                                                         |
|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Normal use**                          | A small amount massaged into clean hands, morning and evening or whenever hands feel dry. Left on the skin                                              |
| **Directions on the tube**              | Massage a small amount into clean hands as often as needed                                                                                              |
| **Cautions on the tube**                | For external use only. Avoid contact with eyes. Do not use on broken skin. If irritation occurs, stop using. Keep out of reach of children              |
| **Foreseeable: more frequent use**      | Likely, because the directions set no maximum. See the note under table A6-1                                                                            |
| **Foreseeable: cracked or broken skin** | Occurs in practice: 5 of the 19 US complaints describe stinging on cracked skin (A9). The tube addresses dry hands and warns against use on broken skin |
| **Foreseeable: other contact**          | Hand-to-mouth and hand-to-eye transfer; use on other body areas; occasional use by older children; transfer to people touched by the user               |

Source: Tidewrack Product Info Sheet, 9 October 2026, sections 1, 2 and 5. The foreseeable uses are a reasoned description, not survey data.

Table A5-2. Durability and labelling

| **Point**                        | **Supported by the data**                       | **On the pack**                 |
|----------------------------------|-------------------------------------------------|---------------------------------|
| **Minimum durability, unopened** | 36 months, below 25 °C, protected from freezing | No date (longer than 30 months) |
| **Period after opening**         | 12 months                                       | Open-jar symbol, 12M            |


… (the rest is in the original file)
