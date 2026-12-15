"""Fail-closed Paper S LP price-basis and PV DC-to-AC static provenance audit.

Inspects the exact locked source modules of the four-state siting LP path.
This is source-code semantics QA; it does NOT infer a 2023 price year or
certify model economics, publisher hourly MWh, or a universal repository scan.
"""
import ast, argparse, json, hashlib
from pathlib import Path

SOURCES={
 'solver':'src/energy_transition/efs_cyclic_storage_lp.py',
 'pv':'src/energy_transition/reeds2022_county_ac_normalized_2030.py',
 'siting':'src/energy_transition/reeds2022_eia2025_spatial_reweighted_lp.py',
 'interannual':'src/energy_transition/reeds2022_four_weather_year_siting_lp.py',
}
def module(repo, key):
    path=repo/SOURCES[key]
    src=path.read_text(encoding='utf-8')
    return ast.parse(src),src,hashlib.sha256(src.encode()).hexdigest()

def constant_default(fn, name):
    names=[p.arg for p in fn.args.args]
    defaults=fn.args.defaults
    mapping=dict(zip(names[-len(defaults):],defaults)) if defaults else {}
    mapping.update(zip((p.arg for p in fn.args.kwonlyargs),fn.args.kw_defaults))
    value=mapping.get(name)
    return value.value if isinstance(value,ast.Constant) else None

def call_name(call):
    f=call.func
    return f.id if isinstance(f,ast.Name) else (f.attr if isinstance(f,ast.Attribute) else '')

def audit(repo):
    trees={};texts={};digests={}
    for k in SOURCES:
        trees[k],texts[k],digests[k]=module(repo,k)
    solver=next(n for n in trees['solver'].body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=='solve_zone')
    renew=constant_default(solver,'renewable_unit_cost')
    firm=constant_default(solver,'firm_unit_cost')
    if (renew,firm)!=(5.0,90.0):raise AssertionError('Source LP coefficients changed')
    if 'original_objective=np.tile([renewable_unit_cost,renewable_unit_cost,0.,firm_unit_cost,0.,0.],n)' not in texts['solver']:
        raise AssertionError('LP objective coefficient placement changed')
    pv=trees['pv']
    ilr=next(n.value.value for n in pv.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ILR' for t in n.targets))
    tol=next(n.value.value for n in pv.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ROUNDING_EXCESS_TOL' for t in n.targets))
    assert abs(ilr-1.34)<1e-12 and abs(tol-1e-4)<1e-12
    norm=next(n for n in pv.body if isinstance(n,ast.FunctionDef) and n.name=='normalized_pv_ac_cf')
    norm_source=ast.get_source_segment(texts['pv'],norm)
    assert 'converted=x*ilr' in norm_source and 'np.clip(converted,0.,1.)' in norm_source
    calls={}
    for key in ('pv','siting','interannual'):
        found=[n for n in ast.walk(trees[key]) if isinstance(n,ast.Call) and call_name(n)=='normalized_pv_ac_cf']
        if len(found)!=1:raise AssertionError(f'Unexpected AC normalization count in {key}: {len(found)}')
        outer=found[0]
        nested=[n for n in ast.walk(outer) if isinstance(n,ast.Call) and call_name(n)=='normalized_pv_ac_cf']
        if len(nested)!=1:raise AssertionError(f'Nested PV conversion in {key}')
        calls[key]=len(found)
    for key in ('siting','interannual'):
        calls_solver=[n for n in ast.walk(trees[key]) if isinstance(n,ast.Call) and call_name(n)=='solve_zone']
        if not calls_solver:raise AssertionError(f'No LP solver call in {key}')
        for c in calls_solver:
            kw={x.arg:x.value for x in c.keywords}
            assert isinstance(kw['renewable_unit_cost'],ast.Constant) and kw['renewable_unit_cost'].value==5.0
            assert isinstance(kw['firm_unit_cost'],ast.Constant) and kw['firm_unit_cost'].value==90.0
    # No authenticated currency-year metadata is encoded in these scalar defaults.
    return {
        'audit_type':'four_core_modules_static_source_semantics_NOT_full_repo',
        'LP_renewable_coefficient_model_USD_per_MWh':renew,
        'LP_firm_coefficient_model_USD_per_MWh':firm,
        'model_currency_price_year_documented_in_solver':False,
        'ATB_2023_USD_automatically_comparable':False,
        'AC_ILR':ilr,'publisher_rounding_clip_tolerance':tol,
        'normalized_pv_ac_cf_calls_in_covered_paths':calls,
        'theoretical_PV_basis':['source_cf_MW_AC_grid_per_MW_DC_array',
                                 'LP_cf_MW_AC_grid_per_MW_AC_nameplate'],
        'county_spectral_CF_stays_native_denominator':True,
        'physical_hourly_MWh_certified':False,
        'source_sha256':digests,
        'review_required':'Inspect newly added LP branches independently; source static audit does not certify all paths.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',default='.');p.add_argument('--out',required=True);a=p.parse_args()
    report=audit(Path(a.repo))
    out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('PAPER_S_R33_COST_BASIS_AND_PV_AC_SOURCE_AUDIT_PASS')
if __name__=='__main__':main()
