"""Paper S Phase VI: feasible *forward-only* greedy storage schedule.

This is NOT the cyclic, cost-minimizing HiGHS dispatch of Paper S's 480 LPs.
It uses zero initial SOC and permits nonzero terminal SOC (reported explicitly).
Charge from contemporaneous modeled renewable surplus; discharge only against
contemporaneous net load. No surplus energy can be spent twice.
"""
from __future__ import annotations

import numpy as np

def greedy_surplus_only(netload, *, power_mw, duration_h, roundtrip_efficiency=0.9):
    n=np.asarray(netload,dtype=float)
    if n.ndim!=1 or not len(n) or not np.isfinite(n).all():
        raise ValueError("Invalid net-load input")
    if not np.isfinite(power_mw) or power_mw<=0 or duration_h not in (4,8):
        raise ValueError("Invalid storage size")
    if not np.isfinite(roundtrip_efficiency) or not 0<roundtrip_efficiency<=1:
        raise ValueError("Invalid storage efficiency")
    eta=float(np.sqrt(roundtrip_efficiency))
    capacity=float(power_mw*duration_h)
    soc=0.;charge_total=0.;discharge_total=0.
    max_soc=0.;deficit_total=0.;surplus_total=0.
    charge_hours=0;discharge_hours=0
    for net in n:
        if net<0:
            source=-float(net)
            surplus_total+=source
            charge=min(source,float(power_mw),(capacity-soc)/eta)
            soc+=eta*charge
            charge_total+=charge
            charge_hours+=int(charge>1e-10)
        elif net>0:
            deficit_total+=float(net)
            output=min(float(net),float(power_mw),soc*eta)
            soc-=output/eta
            discharge_total+=output
            discharge_hours+=int(output>1e-10)
        if soc < -1e-7 or soc>capacity+1e-7:
            raise ValueError("Invalid greedy storage SOC bounds")
        max_soc=max(max_soc,soc)
    if not np.isclose(eta*charge_total-discharge_total/eta,soc,atol=1e-5,rtol=1e-10):
        raise ValueError("Greedy SOC energy accounting failed")
    if charge_total>surplus_total+1e-5 or discharge_total>deficit_total+1e-5:
        raise ValueError("Greedy charge or load energy conservation failed")
    return dict(storage_charge_mwh=float(charge_total),
                storage_discharge_mwh=float(discharge_total),
                storage_terminal_soc_mwh=float(soc),
                storage_max_soc_mwh=float(max_soc),
                storage_power_mw=float(power_mw),
                storage_capacity_mwh=capacity,
                deficit_mwh=float(deficit_total),
                surplus_mwh=float(surplus_total),
                charging_hours=charge_hours,discharging_hours=discharge_hours)


def storage_greedy_features(netload, power_mw, roundtrip_efficiency):
    runs={d:greedy_surplus_only(netload,power_mw=power_mw,
                               duration_h=d,roundtrip_efficiency=roundtrip_efficiency)
          for d in (4,8)}
    r={}
    for d in (4,8):
        for k in ("storage_charge_mwh","storage_discharge_mwh",
                  "storage_terminal_soc_mwh","storage_max_soc_mwh"):
            r[f"greedy_{d}h_{k}"]=runs[d][k]
    r["greedy_8minus4_discharge_mwh"]=(
        runs[8]["storage_discharge_mwh"]-runs[4]["storage_discharge_mwh"])
    r["greedy_8minus4_charge_mwh"]=(
        runs[8]["storage_charge_mwh"]-runs[4]["storage_charge_mwh"])
    r["greedy_8minus4_terminal_soc_mwh"]=(
        runs[8]["storage_terminal_soc_mwh"]-runs[4]["storage_terminal_soc_mwh"])
    return r
