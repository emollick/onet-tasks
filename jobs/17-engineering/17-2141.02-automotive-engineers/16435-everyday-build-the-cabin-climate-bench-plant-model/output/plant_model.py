"""
plant_model.py  -  CabinHold bench plant: T-11 cab, Norrvik CT-9, 400 Ah LFP pack
Dutch Kills Mobile Power LLC      to MS-014 rev B

Stands in for the truck on the other end of run_bench.py. Interface is MS-014 section 3:

    plant = CabinPlant()
    y = plant.reset({"T_air_C": 47, "T_mass_C": 44, "SOC_pct": 100})
    y = plant.step(u, 1.0)

Outputs are values at the end of the step. Discharge current is positive.
Standard library only. No random numbers, no clock: same inputs, same outputs.

To model another cab or pack, edit PARAMS below, or pass only what changes:
    CabinPlant({"UA_body_W_K": 60.0})

What is in it
  Cab    two nodes, air and interior mass. Sun splits between the two. The body, the open
         door and the air-to-interior film are plain conductances.
  CT-9   supplier map (speed x condenser inlet air), return air correction, sensible part
         only to the cab, 100 rpm/s ramp, first-order capacity lag, constant-power drive.
  Pack   OCV(SOC), R0(SOC), two RC pairs, coulomb count on the measured capacity.
  NTC    first-order lag, then rounded to what the ECH reads.
"""
import math
from bisect import bisect_right

# ==== PARAMETERS ==============================================================
# Source tags:  [fit A]  fitted on truck run A          [bench]  fitted on pack bench log
#               [CT9]    Norrvik NV-CT9-PD-03 iss. 3    [MS014]  spec section 3, 4 or 5
PARAMS = {
    # -- cab -------------------------------------------------------------------
    "C_air_J_K":        51300.0,   # J/K    cabin air and what follows it quickly      [fit A]
    "C_mass_J_K":      191900.0,   # J/K    seats, dash, trim                          [fit A]
    "UA_body_W_K":         27.8,   # W/K    cabin air to ambient, doors shut           [fit A]
    "UA_mass_W_K":         89.0,   # W/K    interior mass to cabin air                 [fit A]
    "UA_door_W_K":        127.0,   # W/K    added while the driver door is open        [fit A]
    "A_sun_air_m2":       0.264,   # m2     sun on the rack sensor to cabin air        [fit A]
    "A_sun_mass_m2":      0.624,   # m2     sun on the rack sensor to interior mass    [fit A]
    "Q_person_W":          75.0,   # W      sensible, each, to cabin air               [MS014]

    # -- CT-9 rooftop unit -----------------------------------------------------
    "rpm_min":           1800.0,   # rpm                                               [CT9]
    "rpm_max":           5000.0,   # rpm                                               [CT9]
    "ramp_rpm_s":         100.0,   # rpm/s  up and down while running                  [CT9]
    "cap_lag_90_s":        60.0,   # s      to 90 % of a new capacity (tau = 26.1 s)   [CT9]
    "SHR":                 0.76,   # -      sensible part of total capacity            [CT9]
    "dT_cond_K":            4.0,   # K      condenser inlet air above ambient          [MS014]
    "map_rpm":   [1800.0, 2600.0, 3400.0, 4200.0, 5000.0],       # rpm                 [CT9]
    "map_Tc_F":  [75.0, 85.0, 95.0, 105.0, 115.0],               # degF condenser inlet air
    "map_Q_BTU_h": [                                             # BTU/h total, return air 80 degF
        [ 4350.0,  4150.0, 3900.0, 3650.0, 3350.0],
        [ 6200.0,  5900.0, 5600.0, 5250.0, 4850.0],
        [ 7850.0,  7500.0, 7100.0, 6650.0, 6150.0],
        [ 9350.0,  8950.0, 8500.0, 7950.0, 7350.0],
        [10550.0, 10100.0, 9600.0, 9000.0, 8300.0]],
    "map_P_W": [                                                 # W, without evaporator blower
        [245.0, 265.0,  285.0,  310.0,  340.0],
        [370.0, 400.0,  430.0,  470.0,  510.0],
        [515.0, 555.0,  600.0,  655.0,  710.0],
        [690.0, 740.0,  800.0,  870.0,  945.0],
        [885.0, 955.0, 1030.0, 1120.0, 1220.0]],
    "Tc_F_limits": (75.0, 120.0),  # degF   map end to unit limit. 115-120 extrapolated [CT9]
    "ret_T_F":   [65.0, 70.0, 75.0, 80.0, 85.0, 90.0, 100.0],    # degF return air     [CT9]
    "ret_factor": [0.870, 0.910, 0.955, 1.000, 1.035, 1.065, 1.110],  # end values held outside
    "blower_A":  [0.0, 3.5, 6.0, 9.0],   # A      level 0, 1, 2, 3                     [CT9]
    "blower_heat_V":       12.8,   # V      blower heat to cab = A x this, comp. off   [CT9]
    "V_drive_min_V":       10.5,   # V      constant power down to here [CT9], below it
                                   #        constant current (assumed, no data)

    # -- pack ------------------------------------------------------------------
    "cap_Ah":           384.533,   # Ah     full charge to the 10.0 V stop             [bench]
    "ocv_soc_pct": [0, 0.3, 0.6, 0.9, 1.2, 1.6, 2, 2.5, 3, 4,
                    5, 6.4, 8, 10, 12.5, 15, 20, 25, 30, 35,
                    40, 45, 50, 55, 60, 65, 70, 75, 80, 85,
                    90, 92.5, 95, 97.5, 100],
    "ocv_V":       [10.4130, 10.8140, 11.2289, 11.3806, 11.5184, 11.7017, 11.9034, 12.0201, 12.0971, 12.2764,
                    12.4192, 12.5485, 12.6704, 12.7565, 12.8063, 12.8377, 12.9353, 13.0036, 13.0609, 13.0975,
                    13.1313, 13.1435, 13.1555, 13.1682, 13.1806, 13.2162, 13.2508, 13.2828, 13.3153, 13.3243,
                    13.3350, 13.3469, 13.3598, 13.4390, 13.5200],
                                   # V      at rest, pack posts                        [bench]
    "R0_soc_pct":  [0, 1.2, 6.4, 12, 17, 25, 100],
    "R0_ohm":      [0.003210, 0.003132, 0.002856, 0.002706, 0.002685, 0.002621, 0.002589],
                                   # ohm    series, pack posts                         [bench]
    "R1_ohm":          0.001300,   # ohm    fast pair                                  [bench]
    "tau1_s":              31.9,   # s                                                 [bench]
    "R2_ohm":          0.001896,   # ohm    slow pair                                  [bench]
    "tau2_s":             460.8,   # s                                                 [bench]

    # -- wiring and cabin sensor -----------------------------------------------
    "R_wire_ohm":        0.0018,   # ohm    pack posts to ECH / CT-9, round trip       [MS014]
    "tau_ntc_s":           25.0,   # s                                                 [MS014]
    "ntc_res_C":            0.1,   # degC   resolution read by the ECH                 [MS014]

    # -- faults ----------------------------------------------------------------
    "ntc_open_C":         -40.0,   # degC                                              [MS014]
    "blocked_cool_x":      0.65,   # -      cooling                                    [MS014]
    "blocked_power_x":     1.25,   # -      unit input, blower not affected            [MS014]
}
# ==== END OF PARAMETERS =======================================================

BTU_H_TO_W = 0.29307107
FAULTS = ("NONE", "NTC_OPEN", "COMP_NOSTART", "COND_BLOCKED")


def _c_to_f(T_C):
    return 1.8 * T_C + 32.0


def _segment(x, xs):
    """Index and fraction of x between table points. Fraction leaves 0..1 outside the table."""
    i = min(max(bisect_right(xs, x) - 1, 0), len(xs) - 2)
    return i, (x - xs[i]) / (xs[i + 1] - xs[i])


def _interp(x, xs, ys):
    """Linear, end values held."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    i, f = _segment(x, xs)
    return ys[i] + f * (ys[i + 1] - ys[i])


class CabinPlant:
    def __init__(self, params=None):
        self.p = dict(PARAMS)
        if params:
            unknown = set(params) - set(PARAMS)
            if unknown:
                raise KeyError(f"not a plant parameter: {sorted(unknown)}")
            self.p.update(params)
        self.reset({"T_air_C": 25.0, "T_mass_C": 25.0, "SOC_pct": 100.0})

    # -- interface -------------------------------------------------------------
    def reset(self, ic):
        """Compressor stopped, NTC at cabin air, pack fully rested, no load on the pack."""
        self.T_air = float(ic["T_air_C"])
        self.T_mass = float(ic["T_mass_C"])
        self.soc = min(100.0, max(0.0, float(ic["SOC_pct"])))
        self.T_ntc = self.T_air
        self.rpm = 0.0
        self.Q_tot = 0.0              # total capacity after the lag, W
        self.v1 = self.v2 = 0.0       # RC pair voltages, V
        V, I = self._supply(0.0, 0.0)
        return self._outputs(V, I, 0.0, "NONE")

    def step(self, u, dt):
        p = self.p
        fault = u.get("fault", "NONE") or "NONE"
        if fault not in FAULTS:
            raise ValueError(f"unknown fault: {fault}")
        blocked = fault == "COND_BLOCKED"
        T_amb = float(u["T_amb_C"])
        sun = float(u["solar_Wm2"])
        I_blower = p["blower_A"][min(3, max(0, int(u["blower_lvl_cmd"])))]
        I_const = I_blower + float(u["I_hotel_A"])

        # compressor speed
        cmd = float(u["comp_rpm_cmd"])
        if cmd <= 0.0 or fault == "COMP_NOSTART":
            self.rpm = 0.0            # drive cuts out, rotor at rest within the step
        else:
            cmd = min(p["rpm_max"], max(p["rpm_min"], cmd))
            d = p["ramp_rpm_s"] * dt
            self.rpm += min(d, max(-d, cmd - self.rpm))

        # rooftop unit: cooling (lagged) and input power
        if self.rpm > 0.0:
            Q_map, P_comp = self._ct9_map(self.rpm, T_amb + p["dT_cond_K"])
            Q_map *= _interp(_c_to_f(self.T_air), p["ret_T_F"], p["ret_factor"])
            if blocked:
                Q_map *= p["blocked_cool_x"]
                P_comp *= p["blocked_power_x"]
            tau = p["cap_lag_90_s"] / math.log(10.0)
            self.Q_tot += (Q_map - self.Q_tot) * (1.0 - math.exp(-dt / tau))
            Q_blower = 0.0            # sheet capacity is already net of blower heat
        else:
            P_comp = self.Q_tot = 0.0
            Q_blower = I_blower * p["blower_heat_V"]

        # cab
        Ta, Tm = self.T_air, self.T_mass
        UA = p["UA_body_W_K"] + (p["UA_door_W_K"] if u["door_open"] else 0.0)
        q_mass = p["UA_mass_W_K"] * (Tm - Ta)
        q_air = (UA * (T_amb - Ta) + q_mass + p["A_sun_air_m2"] * sun
                 + p["Q_person_W"] * float(u["occupants"]) + Q_blower - p["SHR"] * self.Q_tot)
        self.T_air = Ta + dt * q_air / p["C_air_J_K"]
        self.T_mass = Tm + dt * (p["A_sun_mass_m2"] * sun - q_mass) / p["C_mass_J_K"]
        self.T_ntc += (self.T_air - self.T_ntc) * (1.0 - math.exp(-dt / p["tau_ntc_s"]))

        # pack: take this step's current out, then read volts and amps at the end of it
        _, I = self._supply(I_const, P_comp)
        self.soc = min(100.0, max(0.0, self.soc - 100.0 * I * dt / 3600.0 / p["cap_Ah"]))
        self.v1 += (I * p["R1_ohm"] - self.v1) * (1.0 - math.exp(-dt / p["tau1_s"]))
        self.v2 += (I * p["R2_ohm"] - self.v2) * (1.0 - math.exp(-dt / p["tau2_s"]))
        V, I = self._supply(I_const, P_comp)
        return self._outputs(V, I, P_comp + I_blower * V, fault)

    # -- internals -------------------------------------------------------------
    def _ct9_map(self, rpm, T_cond_C):
        """Total capacity W at 80 degF return air, and input W without blower."""
        p = self.p
        lo, hi = p["Tc_F_limits"]
        j, g = _segment(min(hi, max(lo, _c_to_f(T_cond_C))), p["map_Tc_F"])
        r = max(rpm, p["rpm_min"])
        i, f = _segment(r, p["map_rpm"])

        def look(m):
            a = m[i][j] + g * (m[i][j + 1] - m[i][j])
            b = m[i + 1][j] + g * (m[i + 1][j + 1] - m[i + 1][j])
            return a + f * (b - a)

        x = rpm / r                   # start ramp below 1800 rpm: in proportion to speed
        return look(p["map_Q_BTU_h"]) * BTU_H_TO_W * x, look(p["map_P_W"]) * x

    def _supply(self, I_const, P_comp):
        """Volts at the ECH / CT-9 node and total pack amps, drive on constant power."""
        p = self.p
        E = _interp(self.soc, p["ocv_soc_pct"], p["ocv_V"]) - self.v1 - self.v2
        R = _interp(self.soc, p["R0_soc_pct"], p["R0_ohm"]) + p["R_wire_ohm"]
        E -= R * I_const
        disc = E * E - 4.0 * R * P_comp
        V = 0.5 * (E + math.sqrt(disc)) if disc > 0.0 else 0.0
        if V < p["V_drive_min_V"]:
            I_drive = P_comp / p["V_drive_min_V"]
            V = E - R * I_drive
        else:
            I_drive = P_comp / V
        return V, I_const + I_drive

    def _outputs(self, V, I, P_unit, fault):
        p = self.p
        res = p["ntc_res_C"]
        ntc = p["ntc_open_C"] if fault == "NTC_OPEN" else round(round(self.T_ntc / res) * res, 6)
        return {"T_cabin_ntc_C": ntc, "V_sense_V": V, "I_batt_A": I, "comp_rpm_fb": self.rpm,
                "T_air_C": self.T_air, "T_mass_C": self.T_mass, "SOC_pct": self.soc,
                "Q_cool_W": p["SHR"] * self.Q_tot, "P_unit_W": P_unit}
