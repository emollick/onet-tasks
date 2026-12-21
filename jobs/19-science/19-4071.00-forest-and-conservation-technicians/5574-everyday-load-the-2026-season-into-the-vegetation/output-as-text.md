# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HabitatVegDB\_2026-11.xlsx

[Open the file](output/HabitatVegDB_2026-11.xlsx) · Excel workbook, 275 KB

**Sheet: README**

| Habitat Lands Vegetation Database |   |   |
|---|---|---|
| Middle Platte Public Power &amp; Irrigation District, Habitat Lands, Grand Island |   |   |
| File version | 2026-11 |   |
| Last updated | 2026-11-09 |   |
| Updated by | Linh McCoy |   |
| Current through | 2026 field season |   |
| Table | Records | What it holds |
| tblUnits | 8 | One row per habitat unit |
| tblTransects | 26 | One row per permanent 50 m transect, active and retired |
| tblSpecies | 74 | Species list, plus BARE and LITT |
| tblCoverClass | 6 | Daubenmire classes and midpoints |
| tblVisits | 144 | One row per transect per year |
| tblCover | 9586 | One row per species per quadrat per visit |
| tblTreatments | 41 | One row per completed treatment per unit, 2021 on |
| sumUnitYear and sumNoxious are values worked out from the tables after each season's load. Definitions are in the Protocol, section 6. |   |   |
| Every load or edit gets a line in tblChangeLog. Fields are described in DataDictionary. |   |   |

**Sheet: tblUnits**

| UnitID | UnitName | County | Legal | Acres | CommunityType | YearAcquired | Status |
|---|---|---|---|---|---|---|---|
| SHO | Shoemaker Meadow | Hall | NW1/4 &amp; N1/2 SW1/4 Sec 14, T10N R10W | 212 | Wet meadow | 2009 | Active |
| WRB | Wood River Bend | Hall | Pt SE1/4 Sec 22, T10N R11W | 148 | Tallgrass restoration | 2012 | Active |
| CTI | Cottonwood Island | Hall | Pt Secs 9 &amp; 10, T9N R12W | 305 | Riparian woodland | 2004 | Active |
| MSL | Martin's Slough | Merrick | Pt W1/2 Sec 27, T13N R6W | 96 | Wet meadow | 2015 | Active |
| PRC | Prairie Creek | Merrick | SW1/4 &amp; Pt SE1/4 Sec 8, T13N R8W | 174 | Tallgrass restoration | 2014 | Active |
| CLK | Clarks Bottom | Merrick | Pt Sec 31, T14N R5W, riverward of levee | 131 | Riparian woodland | 2007 | Active |
| LPS | Loup Sands | Howard | W1/2 &amp; W1/2 SE1/4 Sec 20, T13N R10W | 388 | Sand prairie | 2011 | Active |
| ALD | Alda North | Hall | W1/2 SW1/4 Sec 33, T11N R10W | 82 | Tallgrass restoration | 2017 | Active |

**Sheet: tblTransects**

| TransectID | UnitID | DateEstablished | StartE | StartN | Azimuth | Length\_m | Status | DateRetired | ReplacedBy | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| SHO-01 | SHO | 2021-06-01 | 545992 | 4520912 | 90 | 50 | Active |   |   |   |
| SHO-02 | SHO | 2021-06-01 | 546150 | 4520709 | 300 | 50 | Active |   |   |   |
| SHO-03 | SHO | 2021-06-01 | 546449 | 4521244 | 135 | 50 | Active |   |   |   |
| WRB-01 | WRB | 2021-06-02 | 534991 | 4518997 | 105 | 50 | Active |   |   |   |
| WRB-02 | WRB | 2021-06-02 | 534876 | 4519376 | 195 | 50 | Active |   |   |   |
| WRB-03 | WRB | 2021-06-02 | 535196 | 4518857 | 275 | 50 | Active |   |   |   |
| CTI-01 | CTI | 2021-06-07 | 523993 | 4511318 | 270 | 50 | Active |   |   |   |
| CTI-02 | CTI | 2021-06-07 | 524297 | 4511448 | 60 | 50 | Active |   |   |   |
| CTI-03 | CTI | 2021-06-07 | 523852 | 4511397 | 105 | 50 | Active |   |   |   |
| MSL-01 | MSL | 2021-06-03 | 583044 | 4547523 | 195 | 50 | Active |   |   |   |
| MSL-02 | MSL | 2021-06-03 | 582877 | 4547641 | 115 | 50 | Active |   |   |   |
| MSL-03 | MSL | 2021-06-03 | 582973 | 4547588 | 125 | 50 | Active |   |   |   |
| PRC-01 | PRC | 2021-06-08 | 561343 | 4552133 | 40 | 50 | Active |   |   |   |
| PRC-02 | PRC | 2021-06-08 | 561219 | 4552078 | 155 | 50 | Active |   |   |   |
| PRC-03 | PRC | 2021-06-08 | 561163 | 4551843 | 195 | 50 | Active |   |   |   |
| CLK-01 | CLK | 2021-06-09 | 587771 | 4555789 | 100 | 50 | Active |   |   |   |
| CLK-02 | CLK | 2021-06-09 | 587628 | 4555610 | 290 | 50 | Active |   |   |   |
| CLK-03 | CLK | 2021-06-09 | 587678 | 4555659 | 70 | 50 | Retired | 2026-07-14 | CLK-04 | Start pin and about 15 m of bank lost to high water, June 2026 |
| CLK-04 | CLK | 2026-07-14 | 587656 | 4555601 | 70 | 50 | Active |   |   | Replaces CLK-03; 62 m SSW of old pin |
| LPS-01 | LPS | 2021-06-10 | 541765 | 4548775 | 325 | 50 | Active |   |   |   |
| LPS-02 | LPS | 2021-06-10 | 541364 | 4548922 | 30 | 50 | Active |   |   |   |
| LPS-03 | LPS | 2021-06-10 | 541373 | 4548804 | 35 | 50 | Active |   |   |   |
| ALD-01 | ALD | 2021-06-04 | 542988 | 4525499 | 75 | 50 | Active |   |   |   |
| ALD-02 | ALD | 2021-06-04 | 543186 | 4525458 | 310 | 50 | Active |   |   |   |
| ALD-03 | ALD | 2021-06-04 | 542996 | 4525896 | 275 | 50 | Retired | 2023-06-06 | ALD-04 | Start pin lost to county road widening, spring 2023 |
| ALD-04 | ALD | 2023-06-06 | 543041 | 4525916 | 275 | 50 | Active |   |   | Replaces ALD-03; 49 m ENE of old pin |

**Sheet: tblSpecies**

| SpeciesCode | ScientificName | CommonName | Family | FunctionalGroup | Duration | Nativity | NE\_Noxious | PriorCodes |
|---|---|---|---|---|---|---|---|---|
| ACMI2 | Achillea millefolium | Common yarrow | Asteraceae | Forb | P | Native | N |   |
| AGST2 | Agrostis stolonifera | Redtop / creeping bentgrass | Poaceae | C3 grass | P | Introduced | N |   |
| AMAR2 | Ambrosia artemisiifolia | Annual ragweed | Asteraceae | Forb | A | Native | N |   |
| AMCA6 | Amorpha canescens | Leadplant | Fabaceae | Shrub | P | Native | N |   |
| AMFR | Amorpha fruticosa | False indigo bush | Fabaceae | Shrub | P | Native | N |   |
| AMPS | Ambrosia psilostachya | Western ragweed | Asteraceae | Forb | P | Native | N |   |
| ANGE | Andropogon gerardii | Big bluestem | Poaceae | C4 grass | P | Native | N |   |
| ANHA | Andropogon hallii | Sand bluestem | Poaceae | C4 grass | P | Native | N |   |
| ARLU | Artemisia ludoviciana | White sagebrush | Asteraceae | Forb | P | Native | N |   |
| ASIN | Asclepias incarnata | Swamp milkweed | Asclepiadaceae | Forb | P | Native | N |   |
| ASSY | Asclepias syriaca | Common milkweed | Asclepiadaceae | Forb | P | Native | N |   |
| BARE | Bare ground | Bare ground |   | Ground |   | NA | N |   |
| BOCU | Bouteloua curtipendula | Sideoats grama | Poaceae | C4 grass | P | Native | N |   |
| BODA2 | Bouteloua dactyloides | Buffalograss | Poaceae | C4 grass | P | Native | N | BUDA |
| BOGR2 | Bouteloua gracilis | Blue grama | Poaceae | C4 grass | P | Native | N |   |
| BOHI2 | Bouteloua hirsuta | Hairy grama | Poaceae | C4 grass | P | Native | N |   |
| BRAR5 | Bromus arvensis | Field brome (incl. Japanese brome) | Poaceae | C3 grass | A | Introduced | N | BRJA |
| BRIN2 | Bromus inermis | Smooth brome | Poaceae | C3 grass | P | Introduced | N |   |
| BRTE | Bromus tectorum | Cheatgrass | Poaceae | C3 grass | A | Introduced | N |   |
| CALO | Calamovilfa longifolia | Prairie sandreed | Poaceae | C4 grass | P | Native | N |   |
| CANE2 | Carex nebrascensis | Nebraska sedge | Cyperaceae | Sedge/rush | P | Native | N |   |
| CANU4 | Carduus nutans | Musk thistle | Asteraceae | Forb | B | Introduced | Y |   |
| CAPE42 | Carex pellita | Woolly sedge | Cyperaceae | Sedge/rush | P | Native | N |   |
| CAPR5 | Carex praegracilis | Clustered field sedge | Cyperaceae | Sedge/rush | P | Native | N |   |
| CIAR4 | Cirsium arvense | Canada thistle | Asteraceae | Forb | P | Introduced | Y |   |
| COCA5 | Conyza canadensis | Horseweed | Asteraceae | Forb | A | Native | N |   |
| CODR | Cornus drummondii | Roughleaf dogwood | Cornaceae | Shrub | P | Native | N |   |
| DAPU5 | Dalea purpurea | Purple prairie clover | Fabaceae | Legume | P | Native | N |   |
| DEIL | Desmanthus illinoensis | Illinois bundleflower | Fabaceae | Legume | P | Native | N |   |
| ELAN | Elaeagnus angustifolia | Russian olive | Elaeagnaceae | Tree | P | Introduced | N |   |
| ELCA4 | Elymus canadensis | Canada wildrye | Poaceae | C3 grass | P | Native | N |   |
| ELPA3 | Eleocharis palustris | Common spikerush | Cyperaceae | Sedge/rush | P | Native | N |   |
| EQLA | Equisetum laevigatum | Smooth horsetail | Equisetaceae | Forb | P | Native | N |   |
| EUES | Euphorbia esula | Leafy spurge | Euphorbiaceae | Forb | P | Introduced | Y |   |
| FRPE | Fraxinus pennsylvanica | Green ash | Oleaceae | Tree | P | Native | N |   |
| GLLE3 | Glycyrrhiza lepidota | American licorice | Fabaceae | Legume | P | Native | N |   |
| HECO26 | Hesperostipa comata | Needle and thread | Poaceae | C3 grass | P | Native | N |   |
| HEMA2 | Helianthus maximiliani | Maximilian sunflower | Asteraceae | Forb | P | Native | N |   |
| HEPE | Helianthus petiolaris | Plains sunflower | Asteraceae | Forb | A | Native | N |   |
| JUDU2 | Juncus dudleyi | Dudley's rush | Juncaceae | Sedge/rush | P | Native | N |   |
| JUVI | Juniperus virginiana | Eastern redcedar | Cupressaceae | Tree | P | Native | N |   |
| KOMA | Koeleria macrantha | Prairie Junegrass | Poaceae | C3 grass | P | Native | N |   |
| LECU | Lespedeza cuneata | Sericea lespedeza | Fabaceae | Legume | P | Introduced | Y |   |
| LIPU | Liatris punctata | Dotted blazing star | Asteraceae | Forb | P | Native | N |   |
| LITT | Litter | Litter |   | Ground |   | NA | N |   |
| LOSI | Lobelia siphilitica | Great blue lobelia | Campanulaceae | Forb | P | Native | N |   |
| LYAM | Lycopus americanus | American water horehound | Lamiaceae | Forb | P | Native | N |   |
| LYSA2 | Lythrum salicaria | Purple loosestrife | Lythraceae | Forb | P | Introduced | Y |   |
| MEOF | Melilotus officinalis | Sweetclover | Fabaceae | Legume | B | Introduced | N |   |
| MOFI | Monarda fistulosa | Wild bergamot | Lamiaceae | Forb | P | Native | N |   |
| PASM | Pascopyrum smithii | Western wheatgrass | Poaceae | C3 grass | P | Native | N | AGSM |
| PAVI2 | Panicum virgatum | Switchgrass | Poaceae | C4 grass | P | Native | N |   |
| PHAR3 | Phalaris arundinacea | Reed canarygrass | Poaceae | C3 grass | P | Introduced | N |   |
| PHAU7 | Phragmites australis | Common reed | Poaceae | C3 grass | P | Introduced | Y |   |
| PODE3 | Populus deltoides | Plains cottonwood | Salicaceae | Tree | P | Native | N |   |
| POPR | Poa pratensis | Kentucky bluegrass | Poaceae | C3 grass | P | Introduced | N |   |
| RACO3 | Ratibida columnifera | Upright prairie coneflower | Asteraceae | Forb | P | Native | N |   |
| ROAR3 | Rosa arkansana | Prairie rose | Rosaceae | Shrub | P | Native | N |   |
| SAIN3 | Salix interior | Sandbar willow | Salicaceae | Shrub | P | Native | N | SAEX |

… (15 more rows in the original file)

**Sheet: tblCoverClass**

| CoverClass | RangeLow\_pct | RangeHigh\_pct | Midpoint\_pct |
|---|---|---|---|
| 1 | 0 | 5 | 2.5 |
| 2 | 5 | 25 | 15 |
| 3 | 25 | 50 | 37.5 |
| 4 | 50 | 75 | 62.5 |
| 5 | 75 | 95 | 85 |
| 6 | 95 | 100 | 97.5 |

**Sheet: tblVisits**

| VisitID | TransectID | Year | VisitDate | Observers | QuadratsRead | VOR\_N | VOR\_E | VOR\_S | VOR\_W | VOR\_dm | Litter\_cm | Source | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WRB-01-2021 | WRB-01 | 2021 | 2021-06-15 | AM; JI | 10 | 6 | 5 | 5.5 | 4.5 | 5.25 | 3.1 | Paper |   |
| WRB-02-2021 | WRB-02 | 2021 | 2021-06-15 | AM; JI | 10 | 4.5 | 4 | 2.5 | 4 | 3.75 | 3.2 | Paper |   |
| WRB-03-2021 | WRB-03 | 2021 | 2021-06-15 | AM; JI | 10 | 5 | 4 | 2.5 | 4 | 3.875 | 2.3 | Paper |   |
| SHO-01-2021 | SHO-01 | 2021 | 2021-06-22 | AM; JI | 10 | 5 | 5.5 | 5.5 | 4 | 5 | 2.1 | Paper |   |
| SHO-02-2021 | SHO-02 | 2021 | 2021-06-22 | AM; JI | 10 | 4 | 4.5 | 4 | 4 | 4.125 | 4.2 | Paper |   |
| SHO-03-2021 | SHO-03 | 2021 | 2021-06-22 | AM; JI | 10 | 2.5 | 4 | 4 | 4 | 3.625 | 3.3 | Paper |   |
| LPS-01-2021 | LPS-01 | 2021 | 2021-06-28 | DT; AM | 10 | 2 | 3 | 2.5 | 3 | 2.625 | 3.6 | Paper |   |
| LPS-02-2021 | LPS-02 | 2021 | 2021-06-28 | DT; AM | 10 | 2.5 | 2 | 0.5 | 1.5 | 1.625 | 2.3 | Paper |   |
| LPS-03-2021 | LPS-03 | 2021 | 2021-06-28 | DT; AM | 10 | 2.5 | 3.5 | 2 | 2 | 2.5 | 2.8 | Paper |   |
| MSL-01-2021 | MSL-01 | 2021 | 2021-07-09 | JI; DT | 10 | 5 | 5 | 3 | 5 | 4.5 | 3.4 | Paper |   |
| MSL-02-2021 | MSL-02 | 2021 | 2021-07-09 | JI; DT | 10 | 3.5 | 4.5 | 5 | 3 | 4 | 3.8 | Paper |   |
| MSL-03-2021 | MSL-03 | 2021 | 2021-07-09 | JI; DT | 10 | 6.5 | 6 | 6 | 5 | 5.875 | 1 | Paper |   |
| PRC-01-2021 | PRC-01 | 2021 | 2021-07-14 | JI; AM | 10 | 5.5 | 4 | 6 | 6 | 5.375 | 5.7 | Paper |   |
| PRC-02-2021 | PRC-02 | 2021 | 2021-07-14 | JI; AM | 10 | 7 | 5.5 | 4.5 | 5.5 | 5.625 | 1.9 | Paper |   |
| PRC-03-2021 | PRC-03 | 2021 | 2021-07-14 | JI; AM | 10 | 6 | 5 | 4.5 | 6.5 | 5.5 | 4 | Paper |   |
| CTI-01-2021 | CTI-01 | 2021 | 2021-07-20 | JI; AM | 10 | 5 | 4 | 4 | 2.5 | 3.875 | 2.8 | Paper |   |
| CTI-02-2021 | CTI-02 | 2021 | 2021-07-20 | JI; AM | 10 | 4 | 6 | 4.5 | 5 | 4.875 | 3.4 | Paper |   |
| CTI-03-2021 | CTI-03 | 2021 | 2021-07-20 | JI; AM | 10 | 4 | 4 | 3.5 | 3 | 3.625 | 3.8 | Paper |   |
| CLK-01-2021 | CLK-01 | 2021 | 2021-07-27 | JI; AM | 10 | 3.5 | 5 | 5.5 | 5 | 4.75 | 2.6 | Paper |   |
| CLK-02-2021 | CLK-02 | 2021 | 2021-07-27 | JI; AM | 10 | 5 | 3 | 3.5 | 3.5 | 3.75 | 4.2 | Paper |   |
| CLK-03-2021 | CLK-03 | 2021 | 2021-07-27 | JI; AM | 10 | 3 | 4 | 3 | 4.5 | 3.625 | 2.1 | Paper |   |
| ALD-01-2021 | ALD-01 | 2021 | 2021-08-04 | JI; AM | 10 | 6 | 6 | 6 | 5.5 | 5.875 | 3.8 | Paper |   |
| ALD-02-2021 | ALD-02 | 2021 | 2021-08-04 | JI; AM | 10 | 6 | 6 | 5 | 6.5 | 5.875 | 2.7 | Paper |   |
| ALD-03-2021 | ALD-03 | 2021 | 2021-08-04 | JI; AM | 10 | 6 | 5.5 | 6 | 4.5 | 5.5 | 2.7 | Paper |   |
| WRB-01-2022 | WRB-01 | 2022 | 2022-06-15 | LM; AM | 10 | 3.5 | 4 | 3.5 | 4 | 3.75 | 3.4 | Paper |   |
| WRB-02-2022 | WRB-02 | 2022 | 2022-06-15 | LM; AM | 10 | 5 | 4.5 | 5 | 4.5 | 4.75 | 4 | Paper |   |
| WRB-03-2022 | WRB-03 | 2022 | 2022-06-15 | LM; AM | 10 | 4.5 | 4.5 | 5 | 5 | 4.75 | 2.7 | Paper |   |
| SHO-01-2022 | SHO-01 | 2022 | 2022-06-21 | AM; JI | 10 | 5.5 | 4.5 | 4.5 | 6 | 5.125 | 3.5 | Paper |   |
| SHO-02-2022 | SHO-02 | 2022 | 2022-06-21 | AM; JI | 10 | 4 | 4.5 | 5 | 5 | 4.625 | 3.6 | Paper |   |
| SHO-03-2022 | SHO-03 | 2022 | 2022-06-21 | AM; JI | 10 | 3 | 4 | 4 | 3.5 | 3.625 | 3 | Paper |   |
| LPS-01-2022 | LPS-01 | 2022 | 2022-06-27 | AM; LM | 10 | 2.5 | 1 | 2.5 | 1.5 | 1.875 | 2.7 | Paper |   |
| LPS-02-2022 | LPS-02 | 2022 | 2022-06-27 | AM; LM | 10 | 1.5 | 2 | 2 | 4 | 2.375 | 3.6 | Paper |   |
| LPS-03-2022 | LPS-03 | 2022 | 2022-06-27 | AM; LM | 10 | 2 | 2.5 | 2.5 | 1.5 | 2.125 | 3.2 | Paper |   |
| MSL-01-2022 | MSL-01 | 2022 | 2022-07-06 | LM; AM | 10 | 4.5 | 3 | 3.5 | 3.5 | 3.625 | 3.2 | Paper |   |
| MSL-02-2022 | MSL-02 | 2022 | 2022-07-06 | LM; AM | 10 | 5.5 | 4.5 | 4 | 4 | 4.5 | 1.7 | Paper |   |
| MSL-03-2022 | MSL-03 | 2022 | 2022-07-06 | LM; AM | 10 | 6 | 4.5 | 4 | 5.5 | 5 | 1.6 | Paper |   |
| PRC-01-2022 | PRC-01 | 2022 | 2022-07-12 | LM; AM | 10 | 5 | 5 | 4.5 | 4 | 4.625 | 2.7 | Paper |   |
| PRC-02-2022 | PRC-02 | 2022 | 2022-07-12 | LM; AM | 10 | 4.5 | 5 | 5 | 5.5 | 5 | 2.5 | Paper |   |
| PRC-03-2022 | PRC-03 | 2022 | 2022-07-12 | LM; AM | 10 | 5 | 6 | 5.5 | 5 | 5.375 | 4.6 | Paper |   |
| CTI-01-2022 | CTI-01 | 2022 | 2022-07-19 | LM; AM | 10 | 4.5 | 4 | 3 | 3.5 | 3.75 | 4 | Paper |   |
| CTI-02-2022 | CTI-02 | 2022 | 2022-07-19 | LM; AM | 10 | 3 | 2.5 | 3.5 | 4.5 | 3.375 | 2 | Paper |   |
| CTI-03-2022 | CTI-03 | 2022 | 2022-07-19 | LM; AM | 10 | 3 | 4 | 3.5 | 2.5 | 3.25 | 2.1 | Paper |   |
| CLK-01-2022 | CLK-01 | 2022 | 2022-07-26 | AM; LM | 10 | 4 | 5.5 | 3.5 | 4.5 | 4.375 | 4.9 | Paper |   |
| CLK-02-2022 | CLK-02 | 2022 | 2022-07-26 | AM; LM | 10 | 3 | 4 | 3 | 3.5 | 3.375 | 4.8 | Paper |   |
| CLK-03-2022 | CLK-03 | 2022 | 2022-07-26 | AM; LM | 10 | 5 | 4.5 | 4 | 3.5 | 4.25 | 1.2 | Paper |   |
| ALD-01-2022 | ALD-01 | 2022 | 2022-08-03 | AM; LM | 10 | 4 | 5 | 3.5 | 5.5 | 4.5 | 3.6 | Paper |   |
| ALD-02-2022 | ALD-02 | 2022 | 2022-08-03 | AM; LM | 10 | 4.5 | 4.5 | 2.5 | 4.5 | 4 | 2.9 | Paper |   |
| ALD-03-2022 | ALD-03 | 2022 | 2022-08-03 | AM; LM | 10 | 5 | 5 | 6.5 | 5 | 5.375 | 3.5 | Paper |   |
| WRB-01-2023 | WRB-01 | 2023 | 2023-06-13 | CT; LM | 10 | 3.5 | 3.5 | 4 | 4.5 | 3.875 | 4.1 | Tablet |   |
| WRB-02-2023 | WRB-02 | 2023 | 2023-06-13 | CT; LM | 10 | 4 | 4.5 | 4.5 | 4 | 4.25 | 3.2 | Tablet |   |
| WRB-03-2023 | WRB-03 | 2023 | 2023-06-13 | CT; LM | 10 | 3.5 | 3 | 5.5 | 4 | 4 | 3.4 | Tablet |   |
| SHO-01-2023 | SHO-01 | 2023 | 2023-06-21 | LM; CT | 10 | 3.5 | 4 | 1.5 | 3 | 3 | 3.8 | Tablet |   |
| SHO-02-2023 | SHO-02 | 2023 | 2023-06-21 | LM; CT | 10 | 5 | 5 | 5.5 | 5.5 | 5.25 | 3.6 | Tablet |   |
| SHO-03-2023 | SHO-03 | 2023 | 2023-06-21 | LM; CT | 10 | 3.5 | 4.5 | 2.5 | 4.5 | 3.75 | 3.7 | Tablet |   |
| LPS-01-2023 | LPS-01 | 2023 | 2023-06-26 | LM; JI | 10 | 1.5 | 2.5 | 2 | 4 | 2.5 | 2.9 | Tablet |   |
| LPS-02-2023 | LPS-02 | 2023 | 2023-06-26 | LM; JI | 10 | 1 | 1.5 | 1 | 2.5 | 1.5 | 4.3 | Tablet |   |
| LPS-03-2023 | LPS-03 | 2023 | 2023-06-26 | LM; JI | 10 | 1.5 | 2 | 2 | 2 | 1.875 | 3.9 | Tablet |   |
| MSL-01-2023 | MSL-01 | 2023 | 2023-07-06 | JI; CT | 10 | 4.5 | 4.5 | 6.5 | 5.5 | 5.25 | 3.1 | Tablet |   |
| MSL-02-2023 | MSL-02 | 2023 | 2023-07-06 | JI; CT | 10 | 4.5 | 3.5 | 4.5 | 3.5 | 4 | 3.2 | Tablet |   |

… (85 more rows in the original file)

**Sheet: tblCover**

| CoverID | VisitID | Quadrat | SpeciesCode | CoverClass |
|---|---|---|---|---|
| 1 | WRB-01-2021 | 1 | ANGE | 3 |
| 2 | WRB-01-2021 | 1 | PAVI2 | 3 |
| 3 | WRB-01-2021 | 1 | SCSC | 2 |
| 4 | WRB-01-2021 | 1 | BRIN2 | 3 |
| 5 | WRB-01-2021 | 1 | HEMA2 | 1 |
| 6 | WRB-01-2021 | 1 | RACO3 | 2 |
| 7 | WRB-01-2021 | 1 | MOFI | 2 |
| 8 | WRB-01-2021 | 1 | LITT | 3 |
| 9 | WRB-01-2021 | 1 | BARE | 1 |
| 10 | WRB-01-2021 | 2 | ANGE | 2 |
| 11 | WRB-01-2021 | 2 | SCSC | 1 |
| 12 | WRB-01-2021 | 2 | ELCA4 | 2 |
| 13 | WRB-01-2021 | 2 | BRIN2 | 2 |
| 14 | WRB-01-2021 | 2 | POPR | 2 |
| 15 | WRB-01-2021 | 2 | BRAR5 | 1 |
| 16 | WRB-01-2021 | 2 | RACO3 | 1 |
| 17 | WRB-01-2021 | 2 | CIAR4 | 1 |
| 18 | WRB-01-2021 | 2 | LITT | 3 |
| 19 | WRB-01-2021 | 2 | BARE | 2 |
| 20 | WRB-01-2021 | 3 | ANGE | 4 |
| 21 | WRB-01-2021 | 3 | PAVI2 | 1 |
| 22 | WRB-01-2021 | 3 | ELCA4 | 2 |
| 23 | WRB-01-2021 | 3 | DAPU5 | 1 |
| 24 | WRB-01-2021 | 3 | MOFI | 2 |
| 25 | WRB-01-2021 | 3 | CIAR4 | 2 |
| 26 | WRB-01-2021 | 3 | LITT | 4 |
| 27 | WRB-01-2021 | 3 | BARE | 2 |
| 28 | WRB-01-2021 | 4 | ANGE | 2 |
| 29 | WRB-01-2021 | 4 | SONU2 | 3 |
| 30 | WRB-01-2021 | 4 | BOCU | 2 |
| 31 | WRB-01-2021 | 4 | BRAR5 | 2 |
| 32 | WRB-01-2021 | 4 | HEMA2 | 3 |
| 33 | WRB-01-2021 | 4 | DAPU5 | 2 |
| 34 | WRB-01-2021 | 4 | MOFI | 2 |
| 35 | WRB-01-2021 | 4 | AMAR2 | 1 |
| 36 | WRB-01-2021 | 4 | LITT | 3 |
| 37 | WRB-01-2021 | 4 | BARE | 2 |
| 38 | WRB-01-2021 | 5 | ANGE | 3 |
| 39 | WRB-01-2021 | 5 | SONU2 | 2 |
| 40 | WRB-01-2021 | 5 | PAVI2 | 1 |
| 41 | WRB-01-2021 | 5 | ELCA4 | 2 |
| 42 | WRB-01-2021 | 5 | POPR | 2 |
| 43 | WRB-01-2021 | 5 | BRAR5 | 1 |
| 44 | WRB-01-2021 | 5 | LITT | 3 |
| 45 | WRB-01-2021 | 6 | SONU2 | 2 |
| 46 | WRB-01-2021 | 6 | PAVI2 | 2 |
| 47 | WRB-01-2021 | 6 | SCSC | 2 |
| 48 | WRB-01-2021 | 6 | BOCU | 1 |
| 49 | WRB-01-2021 | 6 | ELCA4 | 2 |
| 50 | WRB-01-2021 | 6 | BRIN2 | 3 |
| 51 | WRB-01-2021 | 6 | LITT | 3 |
| 52 | WRB-01-2021 | 6 | BARE | 2 |
| 53 | WRB-01-2021 | 7 | ANGE | 2 |
| 54 | WRB-01-2021 | 7 | PAVI2 | 2 |
| 55 | WRB-01-2021 | 7 | POPR | 2 |
| 56 | WRB-01-2021 | 7 | HEMA2 | 2 |
| 57 | WRB-01-2021 | 7 | LITT | 2 |
| 58 | WRB-01-2021 | 7 | BARE | 2 |
| 59 | WRB-01-2021 | 8 | ANGE | 4 |

… (9,527 more rows in the original file)

**Sheet: tblTreatments**

| TreatmentID | UnitID | Year | StartDate | EndDate | TreatmentType | Method | PartOfUnit | Acres | SpeciesCode | Herbicide | ActiveIngredient | Rate | RateUnit | Additive | Pairs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SHO | 2021 | 2021-03-29 | 2021-03-29 | Burning |   | East half | 104 |   |   |   |   |   |   |   |
| 2 | LPS | 2021 | 2021-05-10 | 2021-08-15 | Grazing |   |   | 388 |   |   |   |   |   |   | 62 |
| 3 | MSL | 2021 | 2021-07-19 | 2021-07-23 | Haying |   |   | 60 |   |   |   |   |   |   |   |
| 4 | CTI | 2021 | 2021-09-08 | 2021-09-08 | Spraying | Helicopter |   | 38 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 5 | CLK | 2021 | 2021-10-01 |   | Tree work | Cut and stump treat |   | 22 | ELAN | Garlon 4 | triclopyr | 25 | % solution | Oil |   |
| 6 | PRC | 2022 | 2022-04-06 | 2022-04-06 | Burning |   |   | 86 |   |   |   |   |   |   |   |
| 7 | ALD | 2022 | 2022-04-06 | 2022-04-06 | Burning |   |   | 40 |   |   |   |   |   |   |   |
| 8 | LPS | 2022 | 2022-05-09 | 2022-08-20 | Grazing |   |   | 388 |   |   |   |   |   |   | 60 |
| 9 | SHO | 2022 | 2022-05-16 | 2022-07-01 | Grazing |   |   | 212 |   |   |   |   |   |   | 48 |
| 10 | WRB | 2022 | 2022-06-07 | 2022-06-07 | Spraying | Spot spray |   | 12 | CANU4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 11 | CTI | 2022 | 2022-09-13 | 2022-09-13 | Spraying | Airboat |   | 21 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 12 | CLK | 2022 | 2022-09-13 | 2022-09-13 | Spraying | Airboat |   | 9 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 13 | LPS | 2022 | 2022-12-01 |   | Tree work | Skid steer shear |   | 55 | JUVI |   |   |   |   |   |   |
| 14 | WRB | 2023 | 2023-04-11 | 2023-04-11 | Burning |   | Whole unit | 148 |   |   |   |   |   |   |   |
| 15 | ALD | 2023 | 2023-04-25 | 2023-04-25 | Seeding | No-till drill |   | 40 |   |   |   |   |   |   |   |
| 16 | LPS | 2023 | 2023-06-01 | 2023-09-01 | Grazing |   | North pasture | 240 |   |   |   |   |   |   | 64 |
| 17 | SHO | 2023 | 2023-06-13 | 2023-06-13 | Spraying | Spot spray |   | 9 | CIAR4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 18 | MSL | 2023 | 2023-07-17 | 2023-07-21 | Haying |   |   | 60 |   |   |   |   |   |   |   |
| 19 | PRC | 2023 | 2023-10-03 | 2023-10-03 | Spraying |   | Patch by the north gate | 6 | EUES | Plateau | imazapic | 8 | oz/ac | MSO |   |
| 20 | LPS | 2024 | 2024-04-02 | 2024-04-02 | Burning |   | SW patch | 130 |   |   |   |   |   |   |   |
| 21 | LPS | 2024 | 2024-05-13 | 2024-08-30 | Grazing |   |   | 388 |   |   |   |   |   |   | 66 |
| 22 | WRB | 2024 | 2024-06-11 | 2024-06-11 | Spraying | Spot spray |   | 8 | CANU4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 23 | PRC | 2024 | 2024-06-11 | 2024-06-11 | Spraying | Spot spray |   | 5 | CANU4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 24 | MSL | 2024 | 2024-07-30 | 2024-07-30 | Spraying | Backpack |   | 2 | LYSA2 | Rodeo | glyphosate | 1.5 | % solution |   |   |
| 25 | CTI | 2024 | 2024-08-27 | 2024-08-27 | Spraying | Airboat |   | 16 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 26 | CLK | 2024 | 2024-11-01 |   | Tree work | Forestry mulcher |   | 18 | ELAN |   |   |   |   |   |   |
| 27 | SHO | 2025 | 2025-03-31 | 2025-03-31 | Burning |   | West half | 108 |   |   |   |   |   |   |   |
| 28 | LPS | 2025 | 2025-05-12 | 2025-08-29 | Grazing |   |   | 388 |   |   |   |   |   |   | 64 |
| 29 | SHO | 2025 | 2025-05-19 | 2025-07-03 | Grazing |   | West half | 108 |   |   |   |   |   |   | 44 |
| 30 | MSL | 2025 | 2025-07-21 | 2025-07-25 | Haying |   |   | 58 |   |   |   |   |   |   |   |
| 31 | CLK | 2025 | 2025-09-09 | 2025-09-09 | Spraying | Ground rig |   | 7 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 32 | PRC | 2025 | 2025-10-07 | 2025-10-07 | Spraying |   | Patch by the north gate | 4 | EUES | Plateau | imazapic | 8 | oz/ac | MSO |   |
| 33 | WRB | 2026 | 2026-04-08 | 2026-04-08 | Burning |   | Whole unit | 148 |   |   |   |   |   |   |   |
| 34 | LPS | 2026 | 2026-05-11 | 2026-08-28 | Grazing |   |   | 388 |   |   |   |   |   |   | 62 |
| 35 | ALD | 2026 | 2026-06-09 | 2026-06-09 | Spraying | Spot spray |   | 6 | CANU4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 36 | WRB | 2026 | 2026-06-09 | 2026-06-09 | Spraying | Spot spray |   | 4 | CANU4 | Milestone | aminopyralid | 7 | oz/ac |   |   |
| 37 | MSL | 2026 | 2026-07-20 | 2026-07-23 | Haying |   | Upper bench | 31 |   |   |   |   |   |   |   |
| 38 | PRC | 2026 | 2026-08-21 | 2026-08-21 | Spraying | Spot spray |   | 1 | LECU | PastureGard HL | triclopyr + fluroxypyr | 1.5 | pt/ac |   |   |
| 39 | CTI | 2026 | 2026-09-02 | 2026-09-02 | Spraying | Airboat |   | 14 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 40 | CLK | 2026 | 2026-09-02 | 2026-09-02 | Spraying | Airboat |   | 6 | PHAU7 | Habitat | imazapyr | 64 | oz/ac |   |   |
| 41 | CTI | 2026 | 2026-10-19 | 2026-10-29 | Tree work | Cut and stump treat |   | 19 | ELAN | Garlon 4 | triclopyr | 25 | % solution | Oil |   |

… (more columns in the original file)

**Sheet: sumUnitYear**

| Year | UnitID | TransectsRead | NativeCover\_pct | IntroducedCover\_pct | RelNativeCover\_pct | NoxiousCover\_pct | BareGround\_pct | Litter\_pct | NativeRichness | MeanVOR\_dm |
|---|---|---|---|---|---|---|---|---|---|---|
| 2021 | ALD | 3 | 70.3 | 17.8 | 79.8 | 0.8 | 9.3 | 33.2 | 18 | 5.75 |
| 2021 | CLK | 3 | 47.1 | 29.9 | 61.1 | 4.3 | 12 | 32.5 | 12 | 4.04 |
| 2021 | CTI | 3 | 29 | 27.2 | 51.6 | 6.5 | 10.3 | 37.6 | 12 | 4.13 |
| 2021 | LPS | 3 | 54.3 | 3.1 | 94.6 | 0 | 10.3 | 34.9 | 18 | 2.25 |
| 2021 | MSL | 3 | 49.8 | 20.4 | 70.9 | 1.8 | 11.4 | 33.8 | 16 | 4.79 |
| 2021 | PRC | 3 | 54.3 | 22.8 | 70.4 | 0.1 | 11.6 | 36.3 | 16 | 5.5 |
| 2021 | SHO | 3 | 68.8 | 6.3 | 91.7 | 1.7 | 24.8 | 13.6 | 16 | 4.25 |
| 2021 | WRB | 3 | 64.2 | 27.8 | 69.7 | 1.3 | 12.3 | 37 | 16 | 4.29 |
| 2022 | ALD | 3 | 118.6 | 10.8 | 91.7 | 1.7 | 29.6 | 14.8 | 18 | 4.63 |
| 2022 | CLK | 3 | 49.7 | 32.9 | 60.1 | 3.3 | 10.8 | 33.1 | 13 | 4 |
| 2022 | CTI | 3 | 35 | 29.7 | 54.1 | 6.3 | 10.8 | 35.5 | 11 | 3.46 |
| 2022 | LPS | 3 | 64.3 | 4.5 | 93.5 | 0 | 9.8 | 31.8 | 19 | 2.13 |
| 2022 | MSL | 3 | 60.8 | 14.8 | 80.5 | 1.1 | 13.8 | 36.5 | 16 | 4.38 |
| 2022 | PRC | 3 | 86.2 | 5.2 | 94.3 | 0 | 22.5 | 14.9 | 17 | 5 |
| 2022 | SHO | 3 | 60.6 | 14.2 | 81 | 0.5 | 12.6 | 38.1 | 15 | 4.46 |
| 2022 | WRB | 3 | 73.7 | 17.1 | 81.2 | 0.2 | 11.8 | 36 | 17 | 4.42 |
| 2023 | ALD | 3 | 84.8 | 37.5 | 69.3 | 2.2 | 11.3 | 31.6 | 17 | 4.63 |
| 2023 | CLK | 3 | 49.8 | 28.9 | 63.2 | 5.5 | 9.8 | 36.4 | 13 | 3.83 |
| 2023 | CTI | 2 | 54 | 43 | 55.7 | 14.4 | 8.8 | 35.6 | 11 | 3.56 |
| 2023 | LPS | 3 | 49.5 | 3.6 | 93.2 | 0 | 12.3 | 30.8 | 18 | 1.96 |
| 2023 | MSL | 3 | 62.2 | 21.8 | 74 | 1.3 | 10.7 | 40.4 | 16 | 4.67 |
| 2023 | PRC | 3 | 66.6 | 23.3 | 74.1 | 2.1 | 11.6 | 35.8 | 15 | 4.29 |
| 2023 | SHO | 3 | 67.5 | 20.8 | 76.4 | 1.3 | 12.8 | 34.7 | 15 | 4 |
| 2023 | WRB | 3 | 91.9 | 6.5 | 93.4 | 0 | 26.3 | 17.1 | 17 | 4.04 |
| 2024 | ALD | 3 | 78.3 | 20.3 | 79.5 | 2.2 | 11 | 39.3 | 18 | 5.33 |
| 2024 | CLK | 3 | 63.3 | 37.3 | 62.9 | 8.7 | 11.6 | 33.3 | 13 | 4.29 |
| 2024 | CTI | 3 | 40.8 | 32.8 | 55.4 | 10.7 | 12.1 | 34.7 | 13 | 3.83 |
| 2024 | LPS | 3 | 69.6 | 1.7 | 97.7 | 0 | 26.3 | 14.8 | 18 | 2.04 |
| 2024 | MSL | 3 | 47.8 | 16.8 | 74 | 0.9 | 11.1 | 32.1 | 14 | 4.5 |
| 2024 | PRC | 3 | 79 | 21.7 | 78.5 | 0.8 | 10.2 | 34.8 | 17 | 5.46 |
| 2024 | SHO | 3 | 76.1 | 19.8 | 79.4 | 1.2 | 12.8 | 30.3 | 16 | 3.63 |
| 2024 | WRB | 3 | 89.1 | 15.4 | 85.2 | 0.7 | 12 | 39.6 | 17 | 4.42 |
| 2025 | ALD | 3 | 63.9 | 24.3 | 72.4 | 1.7 | 11.9 | 38.5 | 17 | 4.96 |
| 2025 | CLK | 3 | 37.6 | 33 | 53.2 | 6.2 | 8.6 | 38.2 | 13 | 3.58 |
| 2025 | CTI | 3 | 29.4 | 29.1 | 50.3 | 6.9 | 10.9 | 32.6 | 13 | 3.33 |
| 2025 | LPS | 3 | 60.1 | 6.5 | 90.2 | 0 | 7.7 | 38 | 17 | 2.04 |
| 2025 | MSL | 3 | 40.8 | 16.9 | 70.7 | 1.7 | 11.7 | 35.3 | 14 | 4 |
| 2025 | PRC | 3 | 66.2 | 23.6 | 73.7 | 1.3 | 10.3 | 35.2 | 17 | 5.21 |
| 2025 | SHO | 3 | 65.9 | 6.8 | 90.7 | 1.2 | 27 | 15.2 | 16 | 3.96 |
| 2025 | WRB | 3 | 75.6 | 23.1 | 76.6 | 1.3 | 12.3 | 37.9 | 17 | 5.08 |
| 2026 | ALD | 3 | 101.5 | 29.9 | 77.2 | 0.8 | 12.8 | 39.8 | 18 | 5 |
| 2026 | CLK | 3 | 33.4 | 35.9 | 48.2 | 4.2 | 8.5 | 34.6 | 12 | 3.79 |
| 2026 | CTI | 3 | 35.3 | 35.3 | 50 | 10.1 | 12.2 | 37.1 | 13 | 3.79 |
| 2026 | LPS | 3 | 49.9 | 3.1 | 94.2 | 0 | 12.4 | 37.8 | 19 | 1.75 |
| 2026 | MSL | 2 | 46.8 | 17.8 | 72.5 | 0.8 | 10.3 | 31.5 | 13 | 4.81 |
| 2026 | PRC | 3 | 78.8 | 20.4 | 79.4 | 1.5 | 12.2 | 33.8 | 17 | 4.67 |
| 2026 | SHO | 3 | 77.6 | 15.8 | 83.1 | 2.1 | 7.6 | 28.8 | 16 | 4.08 |
| 2026 | WRB | 3 | 91.5 | 10.4 | 89.8 | 0.7 | 28.5 | 14.5 | 16 | 4.83 |

**Sheet: sumNoxious**

| Year | UnitID | TransectID | SpeciesCode | CommonName | Frequency\_pct | MeanCover\_pct |
|---|---|---|---|---|---|---|
| 2021 | ALD | ALD-01 | CANU4 | Musk thistle | 10 | 0.3 |
| 2021 | ALD | ALD-01 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2021 | ALD | ALD-02 | CANU4 | Musk thistle | 20 | 0.5 |
| 2021 | CLK | CLK-01 | CIAR4 | Canada thistle | 20 | 1.8 |
| 2021 | CLK | CLK-01 | PHAU7 | Common reed | 10 | 0.3 |
| 2021 | CLK | CLK-02 | CIAR4 | Canada thistle | 20 | 0.5 |
| 2021 | CLK | CLK-02 | PHAU7 | Common reed | 20 | 5.3 |
| 2021 | CLK | CLK-02 | TARA | Saltcedar | 10 | 1.5 |
| 2021 | CLK | CLK-03 | CIAR4 | Canada thistle | 40 | 3.5 |
| 2021 | CTI | CTI-01 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2021 | CTI | CTI-02 | PHAU7 | Common reed | 50 | 16.5 |
| 2021 | CTI | CTI-03 | PHAU7 | Common reed | 10 | 1.5 |
| 2021 | MSL | MSL-02 | CIAR4 | Canada thistle | 40 | 3.5 |
| 2021 | MSL | MSL-02 | LYSA2 | Purple loosestrife | 20 | 0.5 |
| 2021 | MSL | MSL-03 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2021 | PRC | PRC-01 | CIAR4 | Canada thistle | 10 | 0.3 |
| 2021 | SHO | SHO-01 | LYSA2 | Purple loosestrife | 10 | 1.5 |
| 2021 | SHO | SHO-02 | LYSA2 | Purple loosestrife | 10 | 1.5 |
| 2021 | SHO | SHO-03 | CIAR4 | Canada thistle | 30 | 2 |
| 2021 | WRB | WRB-01 | CIAR4 | Canada thistle | 20 | 1.8 |
| 2021 | WRB | WRB-02 | CANU4 | Musk thistle | 10 | 0.3 |
| 2021 | WRB | WRB-03 | CANU4 | Musk thistle | 20 | 1.8 |
| 2022 | ALD | ALD-01 | CANU4 | Musk thistle | 10 | 1.5 |
| 2022 | ALD | ALD-01 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2022 | ALD | ALD-02 | CANU4 | Musk thistle | 10 | 0.3 |
| 2022 | ALD | ALD-03 | CANU4 | Musk thistle | 10 | 0.3 |
| 2022 | ALD | ALD-03 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2022 | CLK | CLK-01 | PHAU7 | Common reed | 10 | 1.5 |
| 2022 | CLK | CLK-02 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2022 | CLK | CLK-02 | PHAU7 | Common reed | 30 | 3.3 |
| 2022 | CLK | CLK-03 | CIAR4 | Canada thistle | 40 | 3.5 |
| 2022 | CTI | CTI-01 | CIAR4 | Canada thistle | 10 | 0.3 |
| 2022 | CTI | CTI-02 | PHAU7 | Common reed | 20 | 7.5 |
| 2022 | CTI | CTI-02 | TARA | Saltcedar | 10 | 1.5 |
| 2022 | CTI | CTI-03 | PHAU7 | Common reed | 40 | 8.3 |
| 2022 | CTI | CTI-03 | TARA | Saltcedar | 10 | 1.5 |
| 2022 | MSL | MSL-02 | CIAR4 | Canada thistle | 10 | 0.3 |
| 2022 | MSL | MSL-02 | LYSA2 | Purple loosestrife | 20 | 3 |
| 2022 | SHO | SHO-02 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2022 | WRB | WRB-01 | CIAR4 | Canada thistle | 10 | 0.3 |
| 2022 | WRB | WRB-02 | CANU4 | Musk thistle | 10 | 0.3 |
| 2023 | ALD | ALD-01 | CANU4 | Musk thistle | 10 | 1.5 |
| 2023 | ALD | ALD-01 | CIAR4 | Canada thistle | 20 | 1.8 |
| 2023 | ALD | ALD-02 | CANU4 | Musk thistle | 20 | 1.8 |
| 2023 | ALD | ALD-04 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2023 | CLK | CLK-01 | CIAR4 | Canada thistle | 20 | 0.5 |
| 2023 | CLK | CLK-01 | PHAU7 | Common reed | 30 | 4.5 |
| 2023 | CLK | CLK-01 | TARA | Saltcedar | 20 | 3 |
| 2023 | CLK | CLK-02 | CIAR4 | Canada thistle | 10 | 0.3 |
| 2023 | CLK | CLK-02 | PHAU7 | Common reed | 20 | 7.5 |
| 2023 | CLK | CLK-03 | CIAR4 | Canada thistle | 20 | 0.5 |
| 2023 | CLK | CLK-03 | TARA | Saltcedar | 10 | 0.3 |
| 2023 | CTI | CTI-01 | CIAR4 | Canada thistle | 20 | 1.8 |
| 2023 | CTI | CTI-02 | PHAU7 | Common reed | 40 | 27 |
| 2023 | MSL | MSL-02 | CIAR4 | Canada thistle | 10 | 1.5 |
| 2023 | MSL | MSL-02 | LYSA2 | Purple loosestrife | 20 | 0.5 |
| 2023 | MSL | MSL-03 | CIAR4 | Canada thistle | 20 | 1.8 |
| 2023 | PRC | PRC-03 | CANU4 | Musk thistle | 40 | 4.8 |
| 2023 | PRC | PRC-03 | CIAR4 | Canada thistle | 10 | 1.5 |

… (77 more rows in the original file)

**Sheet: tblChangeLog**

| ChangeID | ChangeDate | By | TableName | RecordsAffected | Change | Reason |
|---|---|---|---|---|---|---|
| 1 | 2021-09-20 | LM | all |   | Database built in Excel from the 2021 paper sheets | Replaces the one-sheet-per-unit files |
| 2 | 2021-09-24 | LM | tblVisits, tblCover | 1610 | Loaded 2021 season: 24 visits, 1586 cover records | Annual load |
| 3 | 2021-11-03 | LM | tblSpecies | 1 | PHAR3 set to Introduced | Anna M.: PLANTS lists it as native but we manage against it, so it counts as introduced here |
| 4 | 2022-10-12 | LM | tblVisits, tblCover | 1631 | Loaded 2022 season: 24 visits, 1607 cover records | Annual load |
| 5 | 2022-10-12 | LM | tblSpecies | 1 | Added JUVI | First found 2022 |
| 6 | 2023-10-05 | LM | tblTransects | 2 | ALD-03 set to Retired; ALD-04 added | Start pin lost to road widening |
| 7 | 2023-10-17 | LM | tblVisits, tblCover | 1603 | Loaded 2023 season: 24 visits (CTI-03 not read), 1579 cover records | Annual load |
| 8 | 2024-02-13 | LM | tblSpecies, tblCover |   | BRJA, AGSM, BUDA, SAEX changed to BRAR5, PASM, BODA2, SAIN3 in all years; old codes kept in PriorCodes | Catch up with PLANTS |
| 9 | 2024-11-01 | LM | tblVisits, tblCover | 1659 | Loaded 2024 season: 24 visits, 1635 cover records | Annual load |
| 10 | 2025-11-20 | LM | tblVisits, tblCover | 1601 | Loaded 2025 season: 24 visits, 1577 cover records | Annual load |
| 11 | 2025-12-04 | LM | sumUnitYear, sumNoxious |   | Summaries extended through 2025 | Annual report |
| 12 | 2026-11-09 | LM | tblTransects | 2 | CLK-03 set to Retired; CLK-04 added | Start pin and bank lost to June high water |
| 13 | 2026-11-09 | LM | tblSpecies | 4 | Added CAPE42, LECU, LOSI, TROC. LECU is on the state noxious list, so NE\_Noxious = Y | First found 2026; names confirmed by AM |
| 14 | 2026-11-09 | LM | tblVisits, tblCover | 1626 | Loaded 2026 season: 24 visits (MSL-02 not read), 1602 cover records | Annual load |
| 15 | 2026-11-09 | LM | tblCover | 41 | 2026 field codes changed at load: BRJA (8), AGSM (5), SAEX (19) to BRAR5, PASM, SAIN3; UNK1 (7) to CAPE42; UNK2 (2) to TROC | Old tablet picklist and old codes on paper; UNKs named by AM |
| 16 | 2026-11-09 | LM | tblCover | 64 | CTI-02-2026 percents converted to cover classes (63 records); ALD-02-2026 Q6 BRIN2 44 loaded as 4 | Per JI notes 10/2/26 |
| 17 | 2026-11-09 | LM | tblVisits, tblCover |   | Tablet forms 4100 (TEST-99) and 4123 (second copy of PRC-02) not loaded | Practice form and double sync, per JI |
| 18 | 2026-11-09 | LM | tblTreatments | 41 | New table. Loaded treatment log 2021 through 10/29/2026; fields added to DataDictionary. WRB burn 3/24/23 and ALD burn 4/14/26 left out, not done | Requested by S. Wheeler; log was only in Word |
| 19 | 2026-11-09 | LM | sumUnitYear, sumNoxious | 31 | Summaries extended through 2026 | Annual report |

**Sheet: DataDictionary**

| TableName | Field | Type | Key | Description |
|---|---|---|---|---|
| tblUnits | UnitID | Text(3) | PK | Unit code |
| tblUnits | UnitName | Text |   | Full name |
| tblUnits | County | Text |   | County |
| tblUnits | Legal | Text |   | Legal description, 6th P.M. |
| tblUnits | Acres | Number |   | Managed acres |
| tblUnits | CommunityType | Text |   | Wet meadow, Tallgrass restoration, Sand prairie or Riparian woodland |
| tblUnits | YearAcquired | Number |   | Year the District took over management |
| tblUnits | Status | Text |   | Active or Inactive |
| tblTransects | TransectID | Text(6) | PK | UnitID plus two-digit number. Numbers are never reused |
| tblTransects | UnitID | Text(3) | FK tblUnits | Unit the transect is in |
| tblTransects | DateEstablished | Date |   | Date start pin was set |
| tblTransects | StartE | Number |   | Start pin easting, m, UTM 14N NAD83 |
| tblTransects | StartN | Number |   | Start pin northing, m, UTM 14N NAD83 |
| tblTransects | Azimuth | Number |   | Degrees true from start pin |
| tblTransects | Length\_m | Number |   | Tape length, m |
| tblTransects | Status | Text |   | Active or Retired |
| tblTransects | DateRetired | Date |   | Blank while active |
| tblTransects | ReplacedBy | Text(6) | FK tblTransects | Replacement transect, if any |
| tblTransects | Notes | Text |   |   |
| tblSpecies | SpeciesCode | Text | PK | USDA PLANTS symbol; BARE and LITT for ground cover |
| tblSpecies | ScientificName | Text |   | Genus and species, no authority |
| tblSpecies | CommonName | Text |   |   |
| tblSpecies | Family | Text |   | As used in the Flora of Nebraska |
| tblSpecies | FunctionalGroup | Text |   | C4 grass, C3 grass, Sedge/rush, Forb, Legume, Shrub, Tree or Ground |
| tblSpecies | Duration | Text(1) |   | A annual, B biennial, P perennial |
| tblSpecies | Nativity | Text |   | Native or Introduced; NA for ground cover |
| tblSpecies | NE\_Noxious | Text(1) |   | Y if on the Nebraska state noxious weed list |
| tblSpecies | PriorCodes | Text |   | Older symbols for the same species |
| tblCoverClass | CoverClass | Number | PK | Daubenmire class 1-6 |
| tblCoverClass | RangeLow\_pct | Number |   |   |
| tblCoverClass | RangeHigh\_pct | Number |   |   |
| tblCoverClass | Midpoint\_pct | Number |   | Used for all cover figures |
| tblVisits | VisitID | Text | PK | TransectID-Year, e.g. SHO-01-2025 |
| tblVisits | TransectID | Text(6) | FK tblTransects |   |
| tblVisits | Year | Number |   | Field season |
| tblVisits | VisitDate | Date |   | Date read; last attempt if not read |
| tblVisits | Observers | Text |   | Initials, separated by semicolon |
| tblVisits | QuadratsRead | Number |   | 0-10. 0 means not read |
| tblVisits | VOR\_N | Number |   | Robel pole reading from the north, dm |
| tblVisits | VOR\_E | Number |   | From the east, dm |
| tblVisits | VOR\_S | Number |   | From the south, dm |
| tblVisits | VOR\_W | Number |   | From the west, dm |
| tblVisits | VOR\_dm | Number |   | Mean of the four readings |
| tblVisits | Litter\_cm | Number |   | Litter depth, cm |
| tblVisits | Source | Text |   | Tablet or Paper |
| tblVisits | Notes | Text |   |   |
| tblCover | CoverID | Number | PK | Running number |
| tblCover | VisitID | Text | FK tblVisits |   |
| tblCover | Quadrat | Number |   | 1-10 |
| tblCover | SpeciesCode | Text | FK tblSpecies |   |
| tblCover | CoverClass | Number | FK tblCoverClass |   |
| tblTreatments | TreatmentID | Number | PK | Running number |
| tblTreatments | UnitID | Text(3) | FK tblUnits | Unit treated. A job covering two units is two records |
| tblTreatments | Year | Number |   | Calendar year of StartDate |
| tblTreatments | StartDate | Date |   | First day of work. The 1st if the log gives only a month, with "Month only" in Notes |
| tblTreatments | EndDate | Date |   | Last day of work; same as StartDate for one-day jobs. Blank if the log gives only a month |
| tblTreatments | TreatmentType | Text |   | Burning, Grazing, Haying, Spraying, Tree work or Seeding |
| tblTreatments | Method | Text |   | Equipment or technique, e.g. Spot spray, Airboat, Cut and stump treat. Blank if not in the log or not needed |
| tblTreatments | PartOfUnit | Text |   | Part of the unit treated, as the log gives it. Blank if the log does not say |

… (35 more rows in the original file)
