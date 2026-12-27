"""Derived metrics only. MAC must come from a validated photon physics engine."""
import math

def metrics(energy_mev, mac_cm2_g, density_g_cm3, thickness_cm):
    vals = (energy_mev, mac_cm2_g, density_g_cm3, thickness_cm)
    if not all(math.isfinite(x) for x in vals):
        raise ValueError("Finite inputs required")
    if energy_mev <= 0 or mac_cm2_g <= 0 or density_g_cm3 <= 0 or thickness_cm < 0:
        raise ValueError("Invalid energy, attenuation, density or thickness")
    lac = mac_cm2_g * density_g_cm3
    optical_depth = lac * thickness_cm
    transmission = math.exp(-optical_depth)
    return dict(energy_MeV=energy_mev, MAC_cm2_g=mac_cm2_g,
                LAC_cm_inv=lac, MFP_cm=1/lac, HVL_cm=math.log(2)/lac,
                TVL_cm=math.log(10)/lac, RPE_percent=-100*math.expm1(-optical_depth),
                transmission_percent=100*transmission)
