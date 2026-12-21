STILLWATER MIAMI ENERGY, GEODETIC CONTROL & MAPPING
GEODETIC CONTROL RELEASE 2026.1
Issued May 15, 2026. Read-me and metadata.

1. FILES
  SME_2026-1_Public_Control.csv     Data file, 132 stations, one row each
  SME_2026-1_Datasheets.pdf         Datasheets, 132 pages, one per station in station order
  SME_2026-1_Change_Notice.pdf      What changed from releases 2022.1 and 2022.1a
  SME_2026-1_README.txt             This file

  This release replaces 2022.1 (06/20/2022) and 2022.1a (10/04/2022).
  The State Plane coordinates in feet in 2022.1a were wrong by about
  3 feet. Read the change notice if you have used them.

2. COVERAGE
  Champaign County, OH         6
  Clark County, OH             9
  Darke County, OH            15
  Greene County, OH           19
  Logan County, OH             6
  Miami County, OH            20
  Montgomery County, OH       26
  Preble County, OH           12
  Shelby County, OH           13
  Wayne County, IN             6
  Total                      132

  Not every station in the network is in this release.

3. REFERENCE SYSTEMS
  Horizontal   NAD 83(2011) epoch 2010.00, from a network adjustment
               constrained to NOAA CORS Network stations, completed
               03/27/2026.
  Vertical     NAVD 88. HT_SOURCE says how each height was determined:
               LEV  differential levelling adjusted to NAVD 88 bench
                    marks (39 stations)
               GPS  ellipsoid height less GEOID18 geoid height
                    (93 stations)
  State Plane  SPCS 83, metres and U.S. survey feet. Zone by county:
               OH N  Ohio North (3401): Logan, Shelby
               OH S  Ohio South (3402): all other Ohio counties listed
               IN E  Indiana East (1301): Wayne County, Indiana
  UTM          Metres. Zone 16N west of 84 degrees west, zone 17N east
               of it. Check UTM_ZONE before you combine stations.
  Feet         1 U.S. survey foot = 1200/3937 metre, exactly.

4. ACCURACY
  Horizontal and vertical network accuracy are at the 95 percent
  confidence level, per FGDC-STD-007.2. Horizontal is the radius of the
  95 percent circle computed from the station's error ellipse. Vertical
  is 1.96 times the standard deviation of the ellipsoid height. It does
  not include the uncertainty of GEOID18 or of the levelling.
  In this release: horizontal 0.007 to 0.016 m, vertical 0.017 to 0.061 m.
  Values are rounded to the digits that accuracy supports. Last digits can
  differ by one when you convert between units.

5. DATA FILE FIELDS (comma-separated, one header row, UTF-8)
  STATION            Designation. RESET and a year mark a replaced mark.
  COUNTY, STATE      County and state where the mark stands
  LATITUDE_N         Degrees minutes seconds, north
  LONGITUDE_W        Degrees minutes seconds, WEST (no minus sign)
  ELLIP_HT_M         Ellipsoid height, metres
  NAVD88_M           Orthometric height, metres
  NAVD88_USFT        Orthometric height, U.S. survey feet
  HT_SOURCE          LEV or GPS, see section 3
  GEOID_MODEL        GEOID18 for GPS heights, blank for LEV
  SPC_ZONE           OH N, OH S or IN E
  SPC_N_M, SPC_E_M   State Plane northing and easting, metres
  SPC_N_USFT, SPC_E_USFT
                     State Plane northing and easting, U.S. survey feet
  CONVERGENCE_DMS    State Plane convergence, deg min sec, with sign
  SCALE_FACTOR       State Plane grid scale factor
  COMBINED_FACTOR    Scale factor times ellipsoid height factor
                     R/(R+h), R = Gaussian mean radius at the station.
                     Ground distance x combined factor = grid distance.
  UTM_ZONE           16N or 17N
  UTM_N_M, UTM_E_M   UTM northing and easting, metres
  HORZ_ACC_95_M, VERT_ACC_95_M
                     Network accuracy, metres, see section 4
  MONUMENT           Type of mark
  DATE_SET           Date the mark was set
  DATE_OBSERVED      Date of the observations behind the values
  CONDITION          GOOD       on the latest visit
                     NOT FOUND  looked for and not found
                     BURIED     located under fill, not uncovered
  CONDITION_DATE     Date of that visit
  LAST_RECOVERED     Date the mark was last recovered or observed
  REMARK             Read this before you use the station
  Dates in the data file are year-month-day.

6. DATASHEETS
  Each page adds the description and the ties to other stations.
  Azimuths are geodetic, from north. Distances are horizontal, on the
  ground at mean mark height. Bearings in the descriptions are geodetic.
  Where a description says private ground, ask before you enter.
  Ties are listed only between stations in this release.

7. CHECK BEFORE YOU USE
  SME 0022 and SME 0104 were not found in April 2026.
  SME 0163 is under about 1.3 ft of fill.
  SME 0042 RESET 2025 is a new mark, not the SME 0042 of release 2022.1.

8. STATEMENT OF USE
  Stillwater Miami Energy provides these values for general reference.
  They are not a substitute for a survey by a registered professional.
  Check at least two stations before relying on any one of them. Report
  damaged or missing marks to geodetic@stillwatermiami.com.

9. CONTACT
  geodetic@stillwatermiami.com
