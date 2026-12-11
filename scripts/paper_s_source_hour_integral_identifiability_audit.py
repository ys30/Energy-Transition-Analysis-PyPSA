"""Paper S: deterministic non-identifiability audit of hourly energy from point CF.

An hourly sequence of on-the-hour instantaneous values does NOT uniquely
determine its within-hour integral. These constructions are synthetic proofs
of non-identifiability, NOT reconstructions of ReEDS renewable generation.
Neither hold nor trapezoid is a publisher-certified physical energy integral.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd

def example(sampled_cf: float = 0.5, excursion: float = 0.4, n: int = 10001):
    """Two smooth physically bounded histories have the same hourly endpoints."""
    if not (0 <= sampled_cf <= 1 and 0 <= excursion <= min(sampled_cf, 1-sampled_cf)):
        raise ValueError("Synthetic CF bounds violated")
    if n < 3 or n % 2 != 1: raise ValueError("Odd resolution >=3 required")
    u=np.linspace(0.0,1.0,n)
    flat=np.full_like(u,sampled_cf)
    higher=sampled_cf+excursion*np.sin(np.pi*u)**2
    lower=sampled_cf-excursion*np.sin(np.pi*u)**2
    assert np.isclose(higher[0],sampled_cf) and np.isclose(higher[-1],sampled_cf)
    assert np.isclose(lower[0],sampled_cf) and np.isclose(lower[-1],sampled_cf)
    assert higher.min() >= 0 and higher.max() <= 1
    assert lower.min() >= 0 and lower.max() <= 1
    integrals={k:float(np.sum((v[:-1]+v[1:])*np.diff(u)/2)) for k,v in
               [('flat',flat),('hidden_increase',higher),('hidden_decrease',lower)]}
    expected={'flat':sampled_cf,'hidden_increase':sampled_cf+excursion/2,
              'hidden_decrease':sampled_cf-excursion/2}
    for k in expected:
        if abs(integrals[k]-expected[k])>1e-7:
            raise AssertionError(f"Unexpected numerical quadrature: {k}")
    # Both point-held and endpoint trapezoid see identical endpoint values.
    return dict(point_cf_at_hour_start=sampled_cf,point_cf_at_hour_end=sampled_cf,
                illustrative_max_excursion=excursion,
                point_hold_assumed_hour_cf=sampled_cf,
                endpoint_trapezoid_assumed_hour_cf=sampled_cf,
                physically_admissible_integral_flat=integrals['flat'],
                physically_admissible_integral_higher=integrals['hidden_increase'],
                physically_admissible_integral_lower=integrals['hidden_decrease'],
                unconstrained_variation_proves_non_identifiability=True,
                example_is_synthetic_not_real_generation=True)

def main():
    a=argparse.ArgumentParser();a.add_argument('--out',required=True)
    out=Path(a.parse_args().out);out.mkdir(parents=True,exist_ok=True)
    cases=[example(.5,.4),example(.25,.2),example(.75,.2)]
    file=out/'PAPER_S_SOURCE_HOUR_INTEGRAL_NONIDENTIFIABILITY_SYNTHETIC.csv'
    pd.DataFrame(cases).to_csv(file,index=False,float_format='%.12g')
    manifest={'status':'SYNTHETIC_MATHEMATICAL_NONIDENTIFIABILITY_ONLY',
              'publisher_certified_physical_hour_energy':False,
              'real_ReEDS_hourly_MWh_estimated':False,
              'notes':'Identical on-the-hour endpoint CF can hide distinct continuous within-hour integrals; no LP inferred.',
              'sha256':{file.name:hashlib.sha256(file.read_bytes()).hexdigest()}}
    (out/'PAPER_S_SOURCE_HOUR_INTEGRAL_NONIDENTIFIABILITY_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('PAPER_S_POINT_SAMPLE_HOUR_INTEGRAL_NONIDENTIFIABILITY_QA_PASS')

if __name__=='__main__': main()
