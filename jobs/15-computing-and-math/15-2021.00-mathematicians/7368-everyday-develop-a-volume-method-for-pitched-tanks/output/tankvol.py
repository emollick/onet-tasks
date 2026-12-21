"""tankvol.py   VT-2 tank volume routine (ENG-118 Rev B, drawing D-0412 Rev A)

Horizontal cylindrical tank, pitched or level, any mix of four head types,
probe at any point along the shell.  Inches and US gallons.

    capacity(tank)      -> gal
    volume(tank, h_in)  -> (gal, status)
    height(tank, gal)   -> (h_in, status)

tank is a dict: d_in, l_in, head_low, head_high, fall_in, probe_in.
Head codes: "FL" flat, "FD" flanged and dished, "EL" 2:1 elliptical,
"HE" hemispherical.

How it works.  Cut the tank into slices square to its axis.  Each slice is a
circle filled to a straight line, and the level on that slice depends only on
where the slice is.  Over the shell the slices add up in closed form.  Over
each head they are added with 32 fixed, weighted slices.  The formulas are
in the method note (VT-2_method_note.docx), sections 3 to 5.
"""

import math

OK = 0
LOW = 1
HIGH = 2
BAD = 3

PI = 3.14159265358979324
CU_IN_PER_GAL = 231.0

# Flanged and dished head, as fractions of D (note section 4).
FD_KNUCKLE = 0.06                      # knuckle radius
FD_RING = 0.44                         # knuckle center to tank axis
FD_CENTER = 0.830662386291807486       # dish center to tangent, sqrt(0.69)
FD_JOIN = 0.0530210033803281374        # tangent to knuckle/dish joint
FD_DEPTH = 0.169337613708192514        # tangent to crown, 1 - FD_CENTER

# Full volume of one head = constant * D^3, cubic inches.
FULL_FD = 0.0809990042911516245
FULL_EL = 0.130899693899574718         # PI / 24
FULL_HE = 0.261799387799149436         # PI / 12

# 16-point Gauss-Legendre rule on -1..1.  Points come in +/- pairs.
GX = (0.0950125098376374402, 0.281603550779258913,
      0.458016777657227386,  0.617876244402643748,
      0.755404408355003034,  0.865631202387831744,
      0.944575023073232576,  0.989400934991649933)
GW = (0.189450610455068496,  0.182603415044923589,
      0.169156519395002538,  0.149595988816576732,
      0.124628971255533872,  0.0951585116824927848,
      0.0622535239386478929, 0.0271524594117540949)

LEVEL_RISE = 0.001     # in.  Less fall than this is worked as level.

HALVINGS = 13          # fixed passes in height(); 144 in / 2^13 = 0.018 in

# ---------------------------------------------------------------- tank record

def _number(x):
    """x as a float, or NaN if it is not a number."""
    if isinstance(x, (str, bytes)):
        return math.nan
    try:
        return float(x)
    except (TypeError, ValueError, OverflowError):
        return math.nan


def _read_tank(tank):
    """(d, l, head_low, head_high, fall, probe), or None if the record is bad."""
    try:
        d = _number(tank["d_in"])
        l = _number(tank["l_in"])
        fall = _number(tank["fall_in"])
        probe = _number(tank["probe_in"])
        head_low = tank["head_low"]
        head_high = tank["head_high"]
    except (KeyError, TypeError, IndexError):
        return None

    # Written so that a NaN fails every test.
    if not (36.0 <= d <= 144.0):
        return None
    if not (24.0 <= l <= 800.0):
        return None
    # 0.5 in per foot is l / 24.  The 1e-9 only absorbs rounding.
    if not (0.0 <= fall <= l / 24.0 + 1.0e-9):
        return None
    if not (0.0 <= probe <= l):
        return None
    if head_low not in ("FL", "FD", "EL", "HE"):
        return None
    if head_high not in ("FL", "FD", "EL", "HE"):
        return None
    return d, l, head_low, head_high, fall, probe


# ------------------------------------------------------------------- geometry

def _segment(r, s):
    """Wetted area of a circle of radius r, liquid line s above its center."""
    if s <= -r:
        return 0.0
    if s >= r:
        return PI * r * r
    return r * r * (PI / 2.0 + math.asin(s / r)) + s * math.sqrt((r - s) * (r + s))


def _segment_sum(r, s):
    """Integral of _segment(r, .) from far below the circle up to s."""
    if s <= -r:
        return 0.0
    if s >= r:
        return PI * r * r * s
    q = math.sqrt((r - s) * (r + s))
    return r * r * (s * (PI / 2.0 + math.asin(s / r)) + q) - q * q * q / 3.0


def _head_radius(code, d, u):
    """Inside radius of a head, u inches outside the tangent line."""
    if code == "FD":
        if u < FD_JOIN * d:
            a = FD_KNUCKLE * d
            return FD_RING * d + math.sqrt((a - u) * (a + u))
        z = FD_CENTER * d + u
        return math.sqrt((d - z) * (d + z))
    if code == "EL":
        z = 2.0 * u
    else:                               # HE
        z = u
    return math.sqrt((d / 2.0 - z) * (d / 2.0 + z))


def _head_volume(code, d, s, t):
    """Liquid in one head, cubic inches.

    s  level above the tank axis at the tangent line
    t  change of that level per inch going outward from the tangent line
    """
    if code == "FL":
        return 0.0
    if code == "FD":
        depth = FD_DEPTH * d
        split = FD_JOIN * d
    elif code == "EL":
        depth = d / 4.0
        split = depth / 2.0
    else:                               # HE
        depth = d / 2.0
        split = depth / 2.0

    total = 0.0
    for panel in range(2):              # tangent to split, split to crown
        if panel == 0:
            mid = split / 2.0
            half = split / 2.0
        else:
            mid = (split + depth) / 2.0
            half = (depth - split) / 2.0
        for i in range(8):
            u = mid - half * GX[i]
            total += half * GW[i] * _segment(_head_radius(code, d, u), s + t * u)
            u = mid + half * GX[i]
            total += half * GW[i] * _segment(_head_radius(code, d, u), s + t * u)
    return total


def _head_full(code, d):
    """Full volume of one head, cubic inches."""
    if code == "FD":
        return FULL_FD * d * d * d
    if code == "EL":
        return FULL_EL * d * d * d
    if code == "HE":
        return FULL_HE * d * d * d
    return 0.0


def _full_gal(d, l, head_low, head_high):
    """Full geometric volume, gallons."""
    shell = PI * d * d / 4.0 * l
    return (shell + _head_full(head_low, d) + _head_full(head_high, d)) / CU_IN_PER_GAL


def _gallons(d, l, head_low, head_high, fall, probe, h):
    """Volume for a good tank record and 0 <= h <= d.  One "evaluation"."""
    r = d / 2.0

    # Level drop per inch of shell.  fall is vertical and l is along the
    # shell (D-0412), so fall / l is the sine of the pitch and this is the
    # tangent.
    t = fall / math.sqrt((l - fall) * (l + fall))

    s_low = h + t * probe - r           # level above axis at low tangent
    s_high = s_low - t * l              # level above axis at high tangent

    if fall < LEVEL_RISE:
        shell = l * _segment(r, (s_low + s_high) / 2.0)
    else:
        shell = (_segment_sum(r, s_low) - _segment_sum(r, s_high)) / t

    low = _head_volume(head_low, d, s_low, t)
    high = _head_volume(head_high, d, s_high, -t)

    gal = (shell + low + high) / CU_IN_PER_GAL
    full = _full_gal(d, l, head_low, head_high)
    if gal > full:                      # last-digit rounding on a full tank
        gal = full
    return gal


# ----------------------------------------------------------- public functions

def capacity(tank):
    """Full geometric volume, gal.  0.0 if the tank record is bad."""
    rec = _read_tank(tank)
    if rec is None:
        return 0.0
    d, l, head_low, head_high, fall, probe = rec
    return _full_gal(d, l, head_low, head_high)


def volume(tank, h_in):
    """Gallons in the tank for product height h_in at the probe."""
    rec = _read_tank(tank)
    h = _number(h_in)
    if rec is None or not math.isfinite(h):
        return 0.0, BAD
    d, l, head_low, head_high, fall, probe = rec

    if h <= 0.0:
        return _gallons(d, l, head_low, head_high, fall, probe, 0.0), LOW
    if h >= d:
        return _gallons(d, l, head_low, head_high, fall, probe, d), HIGH
    return _gallons(d, l, head_low, head_high, fall, probe, h), OK


def height(tank, gal):
    """Product height at the probe for a volume of gal.

    Bisection, then one straight-line step inside the last bracket.
    Always 2 + HALVINGS = 15 volume evaluations, or fewer when LOW or HIGH.
    """
    rec = _read_tank(tank)
    g = _number(gal)
    if rec is None or not math.isfinite(g):
        return 0.0, BAD
    d, l, head_low, head_high, fall, probe = rec

    lo = 0.0
    gal_lo = _gallons(d, l, head_low, head_high, fall, probe, lo)
    if g <= gal_lo:
        return 0.0, LOW
    hi = d
    gal_hi = _gallons(d, l, head_low, head_high, fall, probe, hi)
    if g >= gal_hi:
        return d, HIGH

    # gal_lo < g <= gal_hi holds from here on, so the last line never
    # divides by zero.
    for step in range(HALVINGS):
        mid = (lo + hi) / 2.0
        gal_mid = _gallons(d, l, head_low, head_high, fall, probe, mid)
        if gal_mid < g:
            lo = mid
            gal_lo = gal_mid
        else:
            hi = mid
            gal_hi = gal_mid

    return lo + (hi - lo) * (g - gal_lo) / (gal_hi - gal_lo), OK
