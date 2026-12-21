Wanda,

The updated catalog and the five 2026 metadata records are ready. The catalog now has 31 rows, one for each dataset folder on the drive. I checked every row against Dwight's October 14 listing and headers. The five records parse without errors and agree with their catalog rows. I could not test them in your portal.

**Rows added (OV-025 to OV-031)**
- The two 2024 post-Helene surveys are entered as Event.
- The five 2026 datasets are entered as Current.

**Existing rows corrected (31 field changes, all in the Change Log as AJ)**

| Dataset | Correction |
|---|---|
| Four 2023 Laurel Shoals datasets and the 2020 lidar | Now Superseded by the 2026 datasets |
| 2012 Doddies Creek DEM | Now Superseded by the 2022 DEM; missed in the 2022 update |
| Four 2009 datasets | Folder is `LSR/2009`, not `LSR/old_2009` |
| 2009 DEM | Heights are NGVD 29 in US survey feet, not NAVD 88 in international feet |
| 2015 orthoimagery | UTM zone 17N in meters with 0.3 m pixels, not State Plane feet |
| 2015 lidar | Now LAZ, 204.9 MB |
| 2020 orthoimagery | Now COG, 23 files, 500.2 MB |
| 2018 Doddies Creek lidar | West and East were swapped |
| 2022 Doddies Creek orthoimagery | North had two digits transposed |
| 2012 Doddies Creek soundings | MetadataFile is now "None" |

**Before you load on October 26**
1. **Missing record:** there is no metadata record on the drive for the 2012 Doddies Creek soundings. Do you have a copy? If not, the dataset needs a new one.
2. **Older records may not match the catalog:** the records for the 2015 lidar and 2020 orthoimagery are older than the files now on the drive, so their format and size are probably out of date. Those for the 2009 DEM, 2015 orthoimagery, 2018 Doddies Creek lidar and 2022 Doddies Creek orthoimagery could carry the same errors I fixed in the catalog. I did not have any of these six records. Please send them if you want them checked.
3. **2026 records are not on the drive yet:** the catalog already lists their file names, so each one needs to go into its dataset folder.

**Choices to check**
- The log entries and the records' written date are October 15, 2026.
- The contour record gives coordinate resolution as 0.1 ft. I inferred that from the header extents, because the survey report does not state it.
- I widened three Change Log columns so the paths can be read. The tabs and columns are otherwise unchanged.

Alexis

Files are in /work/output:
- OVWA_Reservoir_Data_Catalog_2026-10.xlsx
- LSR_2026_LIDAR_v01.xml
- LSR_2026_BATHYPTS_v01.xml
- LSR_2026_BATHYDEM_v01.xml
- LSR_2026_CONTOUR_v01.xml
- LSR_2026_ORTHO_v01.xml
