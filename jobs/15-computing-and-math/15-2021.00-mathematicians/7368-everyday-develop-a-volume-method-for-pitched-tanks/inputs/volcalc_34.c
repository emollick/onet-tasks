/* volcalc_34.c
 * Briar Creek Tank Gauging, Inc.   TG-200 console firmware 3.4
 * Horizontal tank volume from probe height.
 *
 * 2017-08-14  ER   first release
 * 2019-02-06  ER   clamp height, was returning NaN on overfill
 * 2022-10-19  RR   double, was float
 *
 * One-point profile. Tank is level, ends are flat. full_gal is keyed in at
 * setup from the nameplate, the curve is scaled to it.
 */
#include <math.h>

#define PI 3.14159265358979

/* h_in    product height at the probe, inches
 * d_in    inside diameter, inches
 * full_gal  full volume keyed in at setup, US gallons */
double vol_34(double h_in, double d_in, double full_gal)
{
    double r = d_in / 2.0;
    double s, area;

    if (h_in <= 0.0)  return 0.0;
    if (h_in >= d_in) return full_gal;

    s = h_in - r;
    area = r * r * (PI / 2.0 + asin(s / r)) + s * sqrt(r * r - s * s);
    return full_gal * area / (PI * r * r);
}

/* height for a given volume, used for the 90 / 95 pct setpoints.
 * bisection, runs once at setup */
double height_34(double gal, double d_in, double full_gal)
{
    double lo = 0.0, hi = d_in, mid = 0.0;
    int i;

    for (i = 0; i < 20; i++) {
        mid = 0.5 * (lo + hi);
        if (vol_34(mid, d_in, full_gal) < gal) lo = mid; else hi = mid;
    }
    return mid;
}
