"""Phase VII controlled counterexamples for greedy SOC scheduling.

A small, stand-alone linear program (SciPy HiGHS) maximizes *illustrative*
price-weighted avoided firm dispatch. No historic Idaho market prices or
source-backed 480 LP cases are implied by these synthetic experiments.
"""
from __future__ import annotations
import numpy as np
from scipy.optimize import linprog


def compare_fixed_profile(netload, deficit_price, *, power_mw=2.,
                          duration_h=4, roundtrip_efficiency=1.):
    n=np.asarray(netload,dtype=float)
    price=np.asarray(deficit_price,dtype=float)
    if (n.ndim!=1 or price.shape!=n.shape or not len(n)
            or not np.isfinite(n).all() or not np.isfinite(price).all()
            or (price<0).any() or not np.isfinite(power_mw) or power_mw<=0
            or duration_h<=0 or not np.isfinite(duration_h)
            or not 0<roundtrip_efficiency<=1):
        raise ValueError("Invalid controlled storage input")
    eta=float(np.sqrt(roundtrip_efficiency))
    size=float(power_mw*duration_h)
    t=len(n)
    # Decision vector = (charge[0:t], discharge[0:t], end_soc[0:t]).
    # Charge and discharge are mutually exclusive by residual-load sign.
    ub_charge=np.minimum(np.maximum(-n,0.),power_mw)
    ub_discharge=np.minimum(np.maximum(n,0.),power_mw)
    bounds=([(0.,float(x)) for x in ub_charge] +
            [(0.,float(x)) for x in ub_discharge] +
            [(0.,size)]*t)
    A=np.zeros((t,3*t))
    for k in range(t):
        A[k,k]=-eta
        A[k,t+k]=1./eta
        A[k,2*t+k]=1.
        if k: A[k,2*t+k-1]=-1.
    # No externally provided battery energy; SOC starts and ends at zero.
    end=np.zeros(3*t);end[3*t-1]=1.
    A=np.vstack([A,end])
    b=np.zeros(t+1)
    c=np.r_[np.zeros(t),-price,np.zeros(t)]
    opt=linprog(c,A_eq=A,b_eq=b,bounds=bounds,method="highs")
    if not opt.success:
        raise RuntimeError(f"Controlled benchmark LP did not solve: {opt.message}")
    charge_opt=opt.x[:t]
    discharge_opt=opt.x[t:2*t]
    soc_opt=opt.x[2*t:]
    soc=0.;gcharge=np.zeros(t);gdischarge=np.zeros(t);gsoc=np.zeros(t)
    for k in range(t):
        if n[k]<0:
            gcharge[k]=min(float(ub_charge[k]),(size-soc)/eta)
            soc+=gcharge[k]*eta
        elif n[k]>0:
            gdischarge[k]=min(float(ub_discharge[k]),soc*eta)
            soc-=gdischarge[k]/eta
        gsoc[k]=soc
    # We deliberately restrict comparisons to test cases where greedy ends
    # empty, so that both schedules satisfy the same zero terminal boundary.
    if abs(gsoc[-1])>1e-7:
        raise ValueError("Greedy terminal SOC not zero; unfair comparison")
    def check(ch,d,states):
        assert np.min(states)>=-1e-7
        assert np.max(states)<=size+1e-7
        assert np.max(ch-ub_charge)<=1e-7
        assert np.max(d-ub_discharge)<=1e-7
        assert np.max(np.abs(states-np.r_[0.,states[:-1]]-eta*ch+d/eta))<1e-7
        assert abs(states[-1])<1e-7
    check(charge_opt,discharge_opt,soc_opt)
    check(gcharge,gdischarge,gsoc)
    greedy_value=float(np.dot(price,gdischarge))
    optimal_value=float(np.dot(price,discharge_opt))
    if optimal_value+1e-7<greedy_value:
        raise AssertionError("HiGHS optimization value below feasible greedy")
    return dict(
        greedy_value=greedy_value,optimal_value=optimal_value,
        improvement=optimal_value-greedy_value,
        greedy_discharge_mwh=float(gdischarge.sum()),
        optimal_discharge_mwh=float(discharge_opt.sum()),
        greedy_discharge_hourly=gdischarge.tolist(),
        optimal_discharge_hourly=discharge_opt.tolist(),
        greedy_soc_hourly=gsoc.tolist(),
        optimal_soc_hourly=soc_opt.tolist(),
        terminal_soc_greedy=float(gsoc[-1]),
        terminal_soc_optimal=float(soc_opt[-1]),
        status="HIGHs_OPTIMAL",
    )


def controlled_examples():
    n=[-2.,2.,2.]
    return {
        "flat_deficit_value":compare_fixed_profile(n,[0.,1.,1.]),
        "late_expensive_deficit":compare_fixed_profile(n,[0.,1.,10.]),
    }


if __name__=="__main__":
    import json
    print(json.dumps(controlled_examples(),indent=2))
