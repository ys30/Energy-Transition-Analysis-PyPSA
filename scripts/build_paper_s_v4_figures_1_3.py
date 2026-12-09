"""Rebuild provenance-bounded Paper S Figure 1 and Figure 3, without an LP solve.

F1 is a reproducible explanatory schematic of INPUT AND MODEL boundaries.
F3 merges actually solved R=2 CO 25/50/75 original grid with independent
40/60 continuation solves, checking 15 weather years each. This is NOT a
publisher-validated hourly renewable-energy integral or causal mechanism.
"""
from __future__ import annotations
import argparse, json, hashlib
from pathlib import Path
import pandas as pd
import numpy as np

YEARS=[2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023]
SHARES=[0.25,0.40,0.50,0.60,0.75]
KEYS=["state","weather_year","renewable_peak_ratio","wind_share_ac"]
VALUE="siting_effect_eia_minus_potential"

def _paired(path):
    df=pd.read_csv(path)
    if not set(KEYS+[VALUE]).issubset(df.columns):
        raise ValueError(f"Missing required paired-effects columns: {path}")
    if df[KEYS].isna().any().any() or df[VALUE].isna().any():
        raise ValueError("Missing paired-year key or siting effects")
    if df.duplicated(KEYS).any():
        raise ValueError(f"Duplicate original paired-effect key in {path}")
    return df[KEYS+[VALUE]].copy()

def select_co(original,additional):
    orig=_paired(original)
    extra=_paired(additional)
    a=orig[(orig.state=="CO") & np.isclose(orig.renewable_peak_ratio,2.0)
        & orig.wind_share_ac.isin([.25,.50,.75])].copy()
    b=extra[(extra.state=="CO") & np.isclose(extra.renewable_peak_ratio,2.0)
        & extra.wind_share_ac.isin([.40,.60])].copy()
    if len(a)!=45 or len(b)!=30:
        raise ValueError(f"Expected 45 original CO + 30 independently new CO pairs, got {len(a)}+{len(b)}")
    v=pd.concat([a,b],ignore_index=True)
    if v.duplicated(KEYS).any() or len(v)!=75:
        raise ValueError("CO 5-share contrast requires exactly 75 unique weather-year pairs")
    for share in SHARES:
        y=v[np.isclose(v.wind_share_ac,share)]
        if sorted(y.weather_year.astype(int).tolist())!=YEARS:
            raise ValueError(f"15 genuine published ReEDS weather years missing: {share}")
    piv=v.pivot(index="weather_year",columns="wind_share_ac",values=VALUE).reindex(index=YEARS,columns=SHARES)
    if piv.isna().any().any():
        raise ValueError("Missing CO contrast grid values")
    nvalley=int(((piv[.5]<piv[.4]) & (piv[.5]<piv[.6])).sum())
    below60=int((piv[.5]<piv[.6]).sum())
    curve=piv[.5]-(piv[.4]+piv[.6])/2
    if nvalley!=12 or below60!=15 or not (curve<0).all():
        raise ValueError(f"CO continuity anchor changed: 50%-valley {nvalley}/15; below60 {below60}/15")
    med=piv.median(axis=0)
    for share,expected in [(0.25,-.164),(0.40,-1.819),(.50,-2.178),(.60,-.301),(.75,2.615)]:
        if abs(float(med[share])-expected)>.003:
            raise ValueError(f"Frozen median changed for share {share}: {med[share]}")
    return piv,med,nvalley,below60,curve

def workflow_figure(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
    fig,ax=plt.subplots(figsize=(12.8,6.8))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0,13);ax.set_ylim(0,7);ax.axis("off")
    def node(x,y,w,h,title,body,fill="#f2f5f8"):
        rect=FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.10,rounding_size=.12",
                            facecolor=fill,edgecolor="#46586a",linewidth=1.3)
        ax.add_patch(rect)
        ax.text(x+w/2,y+h*.70,title,ha="center",va="center",fontsize=11,weight="bold")
        ax.text(x+w/2,y+h*.33,body,ha="center",va="center",fontsize=8.8,linespacing=1.3)
    def arrow(a,b):
        ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=13,
                                    color="#596b7a",lw=1.6))
    node(.4,4.4,3.1,1.65,"ReEDS 2022 v1 wind / PV","15 historical weather years\nInstantaneous county CF")
    node(4.9,4.4,3.1,1.65,"Two county weight schemes","Original ReEDS resource potential\nvs EIA-860 2025 operating fleet")
    node(9.4,4.4,3.1,1.65,"EFS reference 2030 demand","Fixed synthetic hourly profile\nHour-ending MWh/h")
    node(2.1,1.45,3.7,1.55,"Scenario design","4 states × 15 years × 3 R\n× 3 wind shares × 2 weights")
    node(7.2,1.45,3.7,1.55,"Custom SciPy / HiGHS LP","Single-node, 4h vs 8h storage\n1,080 conditional value cases")
    for a,b in [((1.95,4.35),(3.25,3.1)),((6.45,4.35),(5.15,3.1)),
                ((10.95,4.35),(8.9,3.1)),((5.92,2.22),(7.02,2.22))]:arrow(a,b)
    ax.text(6.5,.58,"Source-hour CF → energy is an AUTHOR-DEFINED approximation, not publisher-certified integration.",
            ha="center",fontsize=9,color="#9c302b",weight="bold")
    fig.savefig(path,dpi=245,bbox_inches="tight",facecolor="white")
    plt.close(fig)

def plot_co(piv,med,nvalley,path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(9.5,5.9))
    x=np.array(SHARES)*100
    for year in YEARS:
        ax.plot(x,piv.loc[year].values,alpha=.24,lw=.8,color="#8897a6")
    ax.plot(x,med.values,marker="o",ms=8,lw=2.8,color="#215a89",label="Median of 15 within-year paired differences")
    ax.axhline(0,color="#333333",lw=1,ls="--")
    ax.set_xticks(x,[f"{int(v)}%" for v in x])
    ax.set_ylabel("EIA2025 minus ReEDS-potential value\n[model USD / (added kWh-year)]")
    ax.set_xlabel("Wind share of wind + PV installed AC capacity (R=2.0)")
    ax.set_title("Colorado: conditional spatial-weight siting effect, 15 source-weather years")
    ax.text(.02,.03,f"50% below both 40% and 60% in {nvalley}/15 source years\n"
            "Grey traces: paired differences within individual source-weather years\n"
            "Fixed 2030 demand; instantaneous CF interval convention author-defined",
            transform=ax.transAxes,fontsize=8,ha="left",va="bottom")
    ax.legend(loc="upper left",fontsize=8,frameon=False)
    ax.grid(axis="y",alpha=.2)
    fig.savefig(path,dpi=280,bbox_inches="tight")
    plt.close(fig)

def run(original,additional,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    p,m,n,k,curve=select_co(original,additional)
    workflow_figure(out/"Figure_1_Source_Version_And_Model_Scope_Schematic.png")
    plot_co(p,m,n,out/"Figure_3_CO_R2_WindShare_25_40_50_60_75.png")
    p.to_csv(out/"Figure_3_CO_15year_paired_weather_values.csv",float_format="%.12g")
    result={
      "source_original_run":44209543001,"source_original_artifact":14388326204,
      "source_40_60_run":44449229739,"source_40_60_artifact":14496385838,
      "source_years":YEARS,"co_r":2.0,"shares":SHARES,
      "frozen_median_paired_effects":{str(k):round(float(v),8) for k,v in m.items()},
      "below_both_neighbouring_40_60_years":n,
      "below_60_years":k,"negative_midpoint_curvature_years":int((curve<0).sum()),
      "figure_1_type":"author-designed schematic, not original publisher figure",
      "physical_hour_integral_publisher_validated":False,
      "independent_weather_draws":False,
      "sensitivity_only_no_financial_return":True
    }
    result["files_sha256"]={f.name:hashlib.sha256(f.read_bytes()).hexdigest()
          for f in out.glob("Figure_*.png")}
    (out/"FIGURES_1_3_VALIDATED_SOURCE_MANIFEST.json").write_text(json.dumps(result,indent=2)+"\n")
    print("PAPER_S_V4_FIGURES_1_3_SOURCE_FROZEN_PASS",json.dumps({
        "15_years":len(p),"local_valley":n,"sha":result["files_sha256"]}))
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--original-pairs",type=Path,required=True)
    parser.add_argument("--new-40-60-pairs",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    run(args.original_pairs,args.new_40_60_pairs,args.out)
