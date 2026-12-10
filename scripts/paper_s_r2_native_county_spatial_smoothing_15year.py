"""Paper S R2 T7: original county-class spatial smoothing and 72–168h spectra.

Inputs: publisher-MD5 authenticated native *instantaneous* county CF HDF5
and class-MW source tables + source-audited EIA2025 county spatial shares.
No demand, LP solver, battery dispatch or physical hourly MWh inferred.

Original 15-source-year diagnostic expansion; no causal interpretation.
"""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import h5py
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from energy_transition.reeds2022_county_state_resources import (
    STATES,validate_capacity_key_match,
)
from energy_transition.reeds2022_four_weather_year_siting_lp import SOURCES
from energy_transition.reeds2022_real_resource_intake import require_md5,decode
from energy_transition.reeds2022_eia2025_spatial_reweighted_lp import county_tech_weights,DESIGNS
YEARS=(2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023)
N=8760

def spectral_power(series):
    """Parseval-consistent one-sided spectral energy of mean-centered 8760 points."""
    x=np.asarray(series,dtype=float)
    if x.shape!=(N,) or not np.isfinite(x).all():raise ValueError("Source requires 8760 finite instantaneous CF samples")
    centered=x-x.mean()
    spec=np.abs(np.fft.rfft(centered))**2/N**2
    # Double positive frequencies, except Nyquist (even-length only).
    spec[1:-1]*=2
    frequencies=np.fft.rfftfreq(N,d=1.)
    band=(frequencies>=1/168.)&(frequencies<=1/72.)
    power=float(spec.sum())
    if not np.isclose(power,np.var(x),rtol=1e-9,atol=1e-12):
        raise ValueError("FFT Parseval variance identity drift")
    return power,float(spec[band].sum()),int(band.sum())

def aggregate_counties(h5,sc,shares,tech,years=YEARS):
    require_md5(h5,SOURCES[tech][0])
    require_md5(sc,SOURCES[tech][1])
    source=pd.read_csv(sc,dtype=str)
    if list(source.columns)!=["class|region","MW"]:raise ValueError("Original supply CSV schema changed")
    sh=pd.read_csv(shares,dtype={"county_fips":"string"})
    out=[]
    with h5py.File(h5) as hf:
        names=decode(hf["columns"][:])
        idx=pd.DatetimeIndex(pd.to_datetime(decode(hf["index_0"][:]),errors="raise"))
        tbl=validate_capacity_key_match(names,source["class|region"].tolist(),
             pd.to_numeric(source["MW"],errors="raise"),
             tech=tech,capacity_basis="ac" if tech=="wind" else "dc")
        if names!=tbl.column.tolist() or not np.issubdtype(hf["data"].dtype,np.floating):
            raise ValueError("Original columns or float precision changed")
        for st,state_fips in STATES.items():
            sel=tbl.state_fips.eq(state_fips).to_numpy()
            columns=np.flatnonzero(sel)
            t=tbl.loc[sel].copy()
            if len(columns)<2:raise ValueError("Too few state source classes")
            # Publisher may include zero-MW resource class/county keys.
            # They contribute no source availability; never divide by 0.
            county_capacity=t.groupby("county_fips").capacity_mw.transform("sum")
            live=(county_capacity>0).to_numpy()
            columns=columns[live]
            t=t.loc[live].copy()
            counties=sorted(t.county_fips.unique())
            if len(counties)<2 or len(columns)<2:raise ValueError("Need at least two positive-capacity original counties")
            county_idx=pd.Categorical(t.county_fips,categories=counties).codes
            cap=t.capacity_mw.to_numpy(float)
            county_caps=np.bincount(county_idx,weights=cap,minlength=len(counties))
            if (county_caps<=0).any():raise ValueError("Nonpositive county supply capacity")
            within=cap/county_caps[county_idx]
            # Each county is a physically-defined native ReEDS supply class mixture.
            mat=csr_matrix((within,(np.arange(len(columns)),county_idx)),
                           shape=(len(columns),len(counties)))
            potential,eia=county_tech_weights(tbl,sh,tech,st)
            pw=np.bincount(county_idx,weights=potential[sel],minlength=len(counties))
            fw=np.bincount(county_idx,weights=eia[sel],minlength=len(counties))
            if not np.isclose(pw.sum(),1,atol=1e-10) or not np.isclose(fw.sum(),1,atol=1e-10):
                raise ValueError("County site shares nonconserving")
            if (pw<0).any() or (fw<0).any():raise ValueError("Negative site weight")
            for year in years:
                positions=np.flatnonzero(idx.year==year)
                if len(positions)!=N or not np.array_equal(positions,np.arange(positions[0],positions[0]+N)):
                    raise ValueError("Source weather year missing contiguous 8760 native samples")
                county=np.empty((N,len(counties)),dtype=np.float64)
                for offset in range(0,N,168):
                    subset=positions[offset:offset+168]
                    # Read native rows as contiguous; take columns in memory
                    block=np.asarray(hf["data"][int(subset[0]):int(subset[-1])+1,:],float)[:,columns]
                    if not np.isfinite(block).all() or block.min()<-1e-8 or block.max()>1+1e-8:
                        raise ValueError("Publisher county source CF invalid")
                    county[offset:offset+len(subset)]=block@mat
                if (county<0).any() or (county>1+1e-7).any():raise ValueError("Aggregated county CF beyond input bounds")
                county_mean=county.mean(axis=0)
                county_var=county.var(axis=0)
                for scheme,w,raw in ((DESIGNS[0],pw,potential),(DESIGNS[1],fw,eia)):
                    state_curve=county@w
                    # Raw resource-class aggregation, independently reconstructed
                    # block-by-block against 8760 county time-series.
                    if state_curve.min()<-1e-7 or state_curve.max()>1+1e-7:
                        raise ValueError("Weight-aggregated CF invalid")
                    weighted_individual_var=float(w@county_var)
                    aggregate_var,aggregate_72_168h_power,nfreq=spectral_power(state_curve)
                    if aggregate_var>weighted_individual_var+1e-9:
                        raise ValueError("State aggregate variance above weighted individual county variance")
                    if weighted_individual_var<=1e-12:raise ValueError("Zero county variability")
                    out.append(dict(
                        state=st,technology=tech,source_weather_year=year,
                        county_weight_scheme=scheme,n_resource_classes=int(sel.sum()),
                        n_source_counties=len(counties),
                        n_positive_weight_counties=int((w>0).sum()),
                        county_weight_effective_n=float(1/np.sum(w*w)),
                        weighted_source_cf_mean=float(w@county_mean),
                        weighted_county_variance=float(weighted_individual_var),
                        state_aggregate_cf_variance=aggregate_var,
                        spatial_variance_reduction_fraction=1-aggregate_var/weighted_individual_var,
                        absolute_72_168h_spectral_variance=aggregate_72_168h_power,
                        share_variance_72_168h=aggregate_72_168h_power/aggregate_var,
                        n_72_168h_fourier_bins=nfreq,
                        publisher_cf_representation="instantaneous_on_clock",
                        hourly_energy_integral_publisher_certified=False))
    return pd.DataFrame(out)

def analyze(wind_h5,pv_h5,wind_sc,pv_sc,county_shares,out,years=YEARS):
    if tuple(years)!=YEARS:raise ValueError("Exact original 15-year weather cohort required")
    w=aggregate_counties(wind_h5,wind_sc,county_shares,"wind",years)
    p=aggregate_counties(pv_h5,pv_sc,county_shares,"pv",years)
    df=pd.concat([w,p],ignore_index=True)
    if len(df)!=240 or df.duplicated(["state","technology","source_weather_year","county_weight_scheme"]).any():
        raise ValueError("Expected 4 states ×2 tech ×15 source-years ×2 county-weight schemes")
    expected=pd.MultiIndex.from_product(
        [sorted(STATES),["pv","wind"],YEARS,DESIGNS],
        names=["state","technology","source_weather_year","county_weight_scheme"])
    if not pd.MultiIndex.from_frame(df[list(expected.names)]).sort_values().equals(expected.sort_values()):
        raise ValueError("Incomplete study cell")
    q=df.pivot(index=["state","technology","source_weather_year"],columns="county_weight_scheme",
               values=["weighted_source_cf_mean","spatial_variance_reduction_fraction",
                       "absolute_72_168h_spectral_variance","share_variance_72_168h",
                       "county_weight_effective_n"])
    results=[]
    for key,row in q.iterrows():
        a={"state":key[0],"technology":key[1],"source_weather_year":key[2]}
        for m in q.columns.get_level_values(0).unique():
            a[m+"_fleet_minus_potential"]=float(row[(m,DESIGNS[1])]-row[(m,DESIGNS[0])])
        results.append(a)
    contrast=pd.DataFrame(results)
    if len(contrast)!=120:raise ValueError("Expected 120 scheme-paired source contrasts")
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    summary=out/"PAPER_S_R2_COUNTY_SPATIAL_SMOOTHING_15Y_240_CELLS.csv"
    diff=out/"PAPER_S_R2_COUNTY_WEIGHT_SCHEME_15Y_120_PAIRED_EFFECTS.csv"
    df.to_csv(summary,index=False,float_format="%.12g")
    contrast.to_csv(diff,index=False,float_format="%.12g")
    m={"source_wind_md5":SOURCES["wind"][0],"source_pv_md5":SOURCES["pv"][0],
       "source_wind_sc_md5":SOURCES["wind"][1],"source_pv_sc_md5":SOURCES["pv"][1],
       "eia_county_weight_run":43124063185,
       "weather_years":list(YEARS),"years_are_independent_future_climate":False,
       "states":4,"technologies":2,"county_schemes":2,
       "source_year_tech_state_scheme_cells":240,"within_year_scheme_pairs":120,
       "frequency_band_hours":[72,168],
       "spatial_smoothing":"1 - var(weighted_state_CF)/sum_county(weight*var(county_CF))",
       "not_physical_hour_integrated_mwh":True,
       "no_pv_ac_ilr_applied":True,
       "energy_not_transmission_or_storage_causality":True,
       "files_sha256":{z.name:hashlib.sha256(z.read_bytes()).hexdigest() for z in (summary,diff)}}
    (out/"PAPER_S_R2_COUNTY_SMOOTHING_15Y_SOURCE_MANIFEST.json").write_text(json.dumps(m,indent=2)+"\n")
    print("PAPER_S_R2_COUNTY_DIRECT_SMOOTHING_15Y_240_NATIVE_SOURCE_CELLS_PASS")
    return df,contrast

def main():
    parser=argparse.ArgumentParser()
    for x in ["wind-h5","pv-h5","wind-sc","pv-sc","county-shares","out"]:
        parser.add_argument("--"+x,required=True,type=Path)
    a=parser.parse_args()
    analyze(a.wind_h5,a.pv_h5,a.wind_sc,a.pv_sc,a.county_shares,a.out)
if __name__=="__main__":main()
