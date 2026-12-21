# EP-40 slew axis model: ALL inputs.  Change a number, save, run:  python run_all.py
# Units: kg, mm, N.m, s unless the line says otherwise.  Source in [brackets].

# ------------------------------------------------------------------ production head  [PB-01 rev C, Mass]
HEAD_ITEMS = {
    "Probe mast and slide": 61.5,
    "Feed servo, gearbox, chain case": 17.5,
    "Core probe tube and tip": 24.0,
    "Vacuum hose share": 14.5,
    "Adapter bracket": 12.0,
    "Junction box, cable, guard": 12.5,
}
HEAD_OFFSET = 200.0          # head CG and probe centreline, outboard of flange face [GA-01 note 6]
HEAD_YAW_INERTIA = 7.5       # kg.m2 about its own vertical axis [PB-01]

# ------------------------------------------------------------------ boom and platform
M_OUTER = 75.0               # kg, weighed at WALL_WEIGHED [PB-01]
M_INNER = 53.0               # kg, without flange, weighed at WALL_WEIGHED [PB-01]
M_FLANGE = 9.0               # kg, at flange face [PB-01]
J_PLATFORM = 48.0            # kg.m2, CAD [PB-01]
WALL_WEIGHED = 4.7625        # mm (3/16 in).  Other walls: tube mass scaled by steel area
OUTER_DEPTH, OUTER_WIDTH = 203.2, 152.4   # mm (8 x 6 in), width is horizontal [GA-01]
INNER_DEPTH, INNER_WIDTH = 152.4, 101.6   # mm (6 x 4 in) [GA-01]
OUTER_LENGTH = 2500.0        # mm, slew axis to open end and fixed pads [GA-01]
OUTER_REAR = 400.0           # mm, tail behind slew axis [GA-01]
INNER_LENGTH = 2900.0        # mm, flange face to inboard end and its pads [GA-01]
EXT_MIN, EXT_MAX = 2700.0, 4900.0         # mm extension reading [GA-01]
E_STEEL = 200000.0           # MPa (assumed, handbook)
G_STEEL = 77000.0            # MPa (assumed, handbook)

# ------------------------------------------------------------------ column  [PB-01, GA-01]
COLUMN_OD, COLUMN_WALL, COLUMN_HEIGHT = 273.05, 9.271, 3400.0   # 10.75 in OD, 0.365 in wall

# ------------------------------------------------------------------ drive  [PB-01 Drive, Marlow 4107-EN]
RING_TEETH, PINION_TEETH = 110, 17
MESH_EFF = 0.95
SLEW_FRICTION = 90.0         # N.m at ring, 68 F shop value.  Cold value not measured
MESH_LASH = 0.05             # mm at ring pitch circle
RING_MODULE = 6.0            # mm
GEARBOXES = {
    "PG-115-70":  dict(ratio=70,  rigidity=24.0, T2B=640.0, eff=0.94, inertia=2.6, lash=4.0, n1max=6000, Tmin=-25.0, Tmax=50.0, T2N=340.0),
    "CX-40-100":  dict(ratio=100, rigidity=96.0, T2B=980.0, eff=0.85, inertia=3.1, lash=1.0, n1max=4500, Tmin=-10.0, Tmax=40.0, T2N=560.0),
}                            # rigidity N.m/arcmin at output; inertia kg.cm2 at input; lash arcmin; T in deg C
GEARBOX_RIGIDITY_FACTOR = 1.0   # Marlow: rigidity is up to 15 % lower below half of T2N (then use 0.85)
MOTOR_SPEED_MAX = 3000.0     # rpm, drive trips above
MOTOR_PEAK = 22.0            # N.m
MOTOR_CONT = 6.8             # N.m continuous at 3000 rpm
ROTOR_INERTIA = 11.2         # kg.cm2 incl. brake
ENCODER_COUNTS = 2**20       # per motor rev

# ------------------------------------------------------------------ mule tests  [TR-0426]
PLATE_MASS, PLATE_OFFSET, PLATE_YAW_INERTIA = 48.0, 50.0, 0.9    # kg, mm, kg.m2
TESTS = {
    "T1": dict(file="T1_ringdown_4900_lockpin.csv", ext=4900.0, gearbox=None,        pull=70.0),
    "T2": dict(file="T2_ringdown_4900_brake.csv",   ext=4900.0, gearbox="PG-115-70", pull=70.0),
    "T3": dict(file="T3_ringdown_3600_lockpin.csv", ext=3600.0, gearbox=None,        pull=22.0),
    "T4": dict(file="T4_slew40deg_4300.csv",        ext=4300.0, gearbox="PG-115-70", angle=40.0, vel=0.40, acc=0.55),
}
# Stiffness not in any document.  None = find it from the tests (pads from T1 and T3, mount from T2).
PAD_STIFFNESS = None         # kN/mm per pad set, sideways
MOUNT_STIFFNESS = None       # N.m/rad at slew axis: pinion shaft, mesh and bracket together
# Damping.  None = find it from T1, T2, T3.  ratio = DAMP_BASE + DAMP_PER_MM * flange sway (mm)
DAMP_BASE = None             # fraction of critical
DAMP_PER_MM = None           # per mm of flange sway
DAMP_HIGHER_MODES = 0.03     # tube-wall buzz, gone inside 2 s (assumed, TR-0426 note 2)

# ------------------------------------------------------------------ PS-118 limits and pattern P7
PATTERN_XY = [(2.90, 0.00), (2.60, 2.95), (2.60, 4.30), (0.90, 4.30), (0.00, 2.95),
              (-0.90, 4.30), (-2.60, 4.30), (-2.60, 2.95), (2.90, 0.00)]   # metres; park, holes 1-7, park
STOP_NAMES = ["Park", "1", "2", "3", "4", "5", "6", "7", "Park"]
PATTERN_TIME_MAX = 75.0      # s [4.2]
PROBE_CYCLE = 7.0            # s [4.2]
SWAY_LIMIT = 6.0             # mm [4.3]
POSITION_LIMIT = 25.0        # mm [4.6]
WIND_SPEED = 30 * 0.44704    # m/s (30 mph) [4.5]
AIR_DENSITY = 1.225          # kg/m3
WIND_BOOM_DEPTH, WIND_CF_BOOM = 200.0, 2.0      # mm, -
WIND_HEAD_AREA, WIND_CF_HEAD = 0.55, 1.3        # m2, -
PAD_SLOPE = 1.0              # degrees
SITE_TEMP_MIN, SITE_TEMP_MAX = (-10 - 32) / 1.8, (110 - 32) / 1.8   # deg C (-10 F to 110 F)

# ------------------------------------------------------------------ extension axis: FROZEN [PB-01 Motion]
EXT_VEL, EXT_ACC = 600.0, 1000.0         # mm/s, mm/s2

# ------------------------------------------------------------------ concepts exactly as EP40-CN-014
# motion: vel rad/s, acc rad/s2 at the slew axis, F1/F2 ms
WALL_3_16, WALL_5_16 = 4.7625, 7.9375
CONCEPTS = {
    "Concept 1": dict(title="Mule as built",   gearbox="PG-115-70", wall=WALL_3_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 2": dict(title="Stiff drive",     gearbox="CX-40-100", wall=WALL_3_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 3": dict(title="Stiff boom",      gearbox="PG-115-70", wall=WALL_5_16, vel=0.55, acc=0.90, F1=0,   F2=0),
    "Concept 4": dict(title="Filtered motion", gearbox="PG-115-70", wall=WALL_3_16, vel=0.55, acc=0.90, F1=347, F2=0),
}

# ------------------------------------------------------------------ numerics
ELEMENT_LENGTH = 250.0       # mm
TABLE_STEP = 5.0             # mm, extension step for stored matrices
DT = 0.002                   # s

# ------------------------------------------------------------------ RECOMMENDED: what is typed into the drive
# One row per move, in the units of the HX motion table (AN-31):
#   rpm = velocity at the motor, acc = acceleration and deceleration in rev/s2, F1/F2 = filter times in ms (whole numbers)
RECOMMENDED = dict(
    title="Mule hardware, filters set per move", gearbox="PG-115-70", wall=WALL_3_16,
    table=[
        dict(rpm=2350, acc=55, F1=370, F2=0),     # Park-1
        dict(rpm=1000, acc=15, F1=570, F2=0),     # 1-2
        dict(rpm=1300, acc=25, F1=480, F2=0),     # 2-3
        dict(rpm=1000, acc=15, F1=330, F2=250),   # 3-4
        dict(rpm=1000, acc=15, F1=570, F2=390),   # 4-5
        dict(rpm=1300, acc=45, F1=740, F2=170),   # 5-6
        dict(rpm=1000, acc=20, F1=480, F2=330),   # 6-7
        dict(rpm=2350, acc=45, F1=300, F2=0),     # 7-Park
    ],
)

# ------------------------------------------------------------------ what-if cases in run_all.py
FREQ_ERRORS = [-0.40, -0.35, -0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40]

# Fallback only, NOT for release.  Found with:  python tune.py --freq -30 --band 5 --time 74.8
# run_all.py uses it to show that the same gearbox and boom still work if the real frequency is 30 % low.
FALLBACK_FREQ = -0.30
FALLBACK_TABLE = [
    dict(rpm=2350, acc=55, F1=470, F2=0), dict(rpm=1000, acc=30, F1=730, F2=240), dict(rpm=1600, acc=30, F1=680, F2=0),
    dict(rpm=1000, acc=15, F1=470, F2=360), dict(rpm=1000, acc=15, F1=620, F2=370), dict(rpm=1300, acc=30, F1=730, F2=0),
    dict(rpm=1000, acc=20, F1=630, F2=160), dict(rpm=2350, acc=55, F1=460, F2=0)]

# ------------------------------------------------------------------ settings search (tune.py)
TUNE_BAND = 0.15             # frequency error the settings must tolerate, fraction
TUNE_TIME = 73.0             # s, pattern time to aim for
TUNE_RPM = range(1000, 2400, 150)
TUNE_ACC = range(15, 70, 5)  # rev/s2
TUNE_F1 = [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]      # times the first-mode period at the stop
TUNE_F2 = [0, 0.3, 0.45, 0.6, 0.7, 0.8, 0.9, 1.0]
