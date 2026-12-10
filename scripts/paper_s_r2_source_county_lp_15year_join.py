"""Join 15 original-source county smoothing years to independent optimized LPs.

Input: exact original source-year/technology county contrasts; LP 540 grid pairs
and original 60 wind/PV energy-matched pairs. No new LP and no causal claim.
"""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

YEARS={2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023}
STATES={'AZ','CO','ID','WY'}
METRICS=['spatial_variance_reduction_fraction','weighted_source_cf_mean',
         'absolute_72_168h_spectral_variance','share_variance_72_168h',
         'county_weight_effective_n']
def correlation(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float)
    return float(np.corrcoef(x,y)[0,1]) if len(x)>2 and x.std()>1e-12 and y.std()>1e-12 else np.nan

def analyze(smoothing,grid,energy,out,allow_pilot=False):
    a=pd.read_csv(smoothing)
    b=pd.read_csv(grid)
    c=pd.read_csv(energy)
    years={2012,2023} if allow_pilot else YEARS
    keys=['state','source_weather_year']
    required={f'{m}_fleet_minus_potential' for m in METRICS}
    if not required.issubset(a.columns) or set(a.technology)!={'wind','pv'}:
        raise ValueError('Incomplete source diagnostic columns/technology')
    if set(a.state)!=STATES or set(a.source_weather_year)!=years or len(a)!=8*len(years):
        raise ValueError('Incomplete state/year/tech source coverage')
    if a.duplicated(keys+['technology']).any():raise ValueError('Duplicate source keys')
    wide=a.pivot(index=keys,columns='technology',values=sorted(required))
    wide.columns=[f'{metric}_{tech}' for metric,tech in wide.columns]
    wide=wide.reset_index()
    main=b.loc[np.isclose(b.renewable_peak_ratio,1.5)&np.isclose(b.wind_share_ac,.5),
        ['state','weather_year','siting_effect_eia_minus_potential']]
    if len(main)!=60 or main.duplicated(['state','weather_year']).any() or len(c)!=60 or c.duplicated(['state','weather_year']).any():
        raise ValueError('LP cohort must contain 60 unique source state/year rows')
    paired=main.merge(c[['state','weather_year','original_paired_total','both_tech_equal_shape_effect']],
                      on=['state','weather_year'],validate='one_to_one')
    if len(paired)!=60:raise ValueError('Missing independent LP year')
    discrepancy=float(np.abs(paired.siting_effect_eia_minus_potential-paired.original_paired_total).max())
    if discrepancy>1e-7:raise ValueError('LP source identity drift')
    joined=wide.merge(paired.rename(columns={'weather_year':'source_weather_year'}),
                      on=keys,validate='one_to_one',indicator=True)
    if len(joined)!=4*len(years) or not joined._merge.eq('both').all():
        raise ValueError('Exact year/state match incomplete')
    joined=joined.drop(columns='_merge').sort_values(keys)
    if not np.isfinite(joined.select_dtypes(include='number').to_numpy()).all():
        raise ValueError('Missing/nonfinite matched source values')
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    dest=out/'PAPER_S_R2_SOURCE_LP_EXACT_MATCHED_STATE_YEARS.csv'
    joined.to_csv(dest,index=False,float_format='%.12g')
    outcomes=['siting_effect_eia_minus_potential','both_tech_equal_shape_effect']
    predictors=[f'{m}_fleet_minus_potential_{t}' for m in METRICS for t in ['wind','pv']]
    rows=[]
    for x in predictors:
      for y in outcomes:
        def add(name,sub,px=None,py=None):
          rows.append(dict(predictor=x,outcome=y,subset=name,n=len(sub),
                           pearson_r=correlation(px if px is not None else sub[x],
                                                 py if py is not None else sub[y])))
        add('all',joined)
        for st in sorted(STATES):add('exclude_'+st,joined.loc[joined.state!=st])
        add('within_state_demeaned',joined,
            joined[x]-joined.groupby('state')[x].transform('mean'),
            joined[y]-joined.groupby('state')[y].transform('mean'))
    diag=out/'PAPER_S_R2_SOURCE_LP_DESCRIPTIVE_CORRELATIONS.csv'
    pd.DataFrame(rows).to_csv(diag,index=False,float_format='%.12g')
    manifest={'years':sorted(years),'n_state_years':len(joined),
              'n_source_tech_year_pairs':len(a),'independent_lp_max_discrepancy':discrepancy,
              'R':1.5,'wind_share_ac':.5,'original_instantaneous_cf_not_integrated_MWh':True,
              'no_causal_inference':True,
              'sha256':{z.name:hashlib.sha256(z.read_bytes()).hexdigest() for z in (dest,diag)}}
    (out/'PAPER_S_R2_SOURCE_LP_JOIN_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'PAPER_S_R2_SOURCE_LP_{len(joined)}_MATCHED_STATE_YEAR_QA_PASS')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('smoothing','grid','energy','out'):p.add_argument('--'+name,required=True)
    p.add_argument('--allow-pilot',action='store_true')
    x=p.parse_args()
    analyze(x.smoothing,x.grid,x.energy,x.out,x.allow_pilot)
