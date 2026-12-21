Hi Amy,

TN-26-14 is ready, in the template, as one Word file. The equations agree with Hassan's fits within the limits he gave. For example, the warm-roof error at 4 m comes out at 3.29 mm per kelvin against his 3.30 ± 0.05.

**For Carlos:** the distance equations are in section 5.1, also written as five lines of code. The worked distances for B-05, C-04 and E-02 are in section 6. I compiled the code lines, and they match those distances to 0.1 mm.

| Option | Equation to use | Temperature error left at 4 m | Uncertainty at 4 m (coverage factor 2) |
|---|---|---|---|
| None | Unchanged | 3.3 mm per K long with a warm roof, 3.5 short with a cold one | ± 5.8 mm |
| -R | One equation, warm or cold roof | About 1 mm | ± 5.0 mm |
| -P | Pin scaling, warm or cold roof | 2.8 mm per K long with a warm roof, 1 to 3 mm short with a cold one | ± 7.2 mm |
| -RP | New equation when the roof is warmer, pin scaling when it is colder | Within 1.4 mm warm, 1 to 3 mm short cold | ± 7.5 mm |

- **The -RP switch matters.** The warm-roof equation used under a cold roof would read 39 mm long on C-04.
- **Gas:** none and -R still read 12 mm long at 4 m for each 1 % of CO₂. The pin options remove that.

**For Heather:** a stock LT-40 is off by 1 % of the distance for every 12 °C (22 °F) between roof and liquid. The level reads low under a warm roof and high under a cold one.

**Before we promise corrected accuracy to customers:**
- **Sun coming and going:** Hassan's column took 5 to 6 hours to settle under a warm roof. Until it settles, I calculate that -R and -RP could be off by about 3 mm per kelvin at 4 m. I recommend following one outdoor tank through a sunny day first.
- **Humid air:** all the tests were in dry or CO₂-dosed air. From standard air properties, saturated air at 30 °C would make none and -R read about 27 mm short at 4 m.
- **Range:** the tests stop at 4.6 m, 30 K warmer and 14 K colder. Beyond that, the accuracy is calculated, not measured.

**Before you issue it:**
- I dated it 25 November, the day you asked for, so please change that if it goes out on another day.
- "Approved" is blank for you.
- I could not open the file in Word here. I checked the layout with pictures standing in for the equations, and checked the equations separately, so please page through it once in Word.

Luz

The file is output/TN-26-14_LT-40_distance_equations.docx
