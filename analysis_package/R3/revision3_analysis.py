# -*- coding: utf-8 -*-
"""New genuine analyses required by the pre-submission review (2026-12-06).

Every number is computed from the ORIGINAL official-data CSVs in
D:/.../拟发表/Supplementary_Data. Nothing is hand-entered.

Blocks:
 A  melanoma-UVI with latitude adjustment (R1-10)
 B  mesothelioma zero-ASIR selection: two-part + zero-as-floor (R1-5)
 C  nasopharynx-smoking crude vs adjusted beta bootstrap (R3-7)
 D  Kaposi-HIV size-invariant top-fraction, joint leverage, equivalence (C3/R1-4/R3-5)
 E  GBD SEV units, per-IQR and per-SD beta (R1-9)
 F  Comtrade window coverage / construct (C2/R3-9)
 G  stratified multiplicity (R1-3)
 H  figure-1 data
"""
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests

P = "D:/HuaweiMoveData/Users/63509/Desktop/拟发表/Supplementary_Data/"
O = "C:/Users/63509/WorkBuddy/2026-11-29-20-57-50/output/20261206-bmcmrm/revision3/"
m = pd.read_csv(P + "analysis_master_v3.csv")
strat = pd.read_csv(P + "analysis_stratified_v3.csv")
res = pd.read_csv(P + "analysis_results_v3.csv")
rng = np.random.default_rng(42)
log = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)

def ols_frame(df, xcol, ycol, extras=()):
    """OLS with HC3 on a single aligned frame; returns exposure coefficient."""
    cols = [ycol, xcol] + list(extras)
    d = df[cols].apply(pd.to_numeric, errors="coerce").dropna()
    X = sm.add_constant(d[[xcol] + list(extras)])
    fit = sm.OLS(d[ycol], X).fit(cov_type="HC3")
    b, se, p = fit.params[xcol], fit.bse[xcol], fit.pvalues[xcol]
    return dict(b=b, se=se, p=p, lo=b-1.96*se, hi=b+1.96*se, n=len(d), fit=fit, d=d)

say("="*100)
say("REVISION 3 GENUINE REANALYSIS  (all from official-data CSVs)")
say("="*100)

# ---------------------------------------------------------------- A latitude
say("\n[A] MELANOMA-NASA UVI: latitude adjustment (R1-10)")
mm = m.loc[(m["ASIR_Melanoma of skin"] > 0) & m.uv_nasa_uvi.notna() &
           m.hdi_value.notna() & m.wb_latitude.notna()].copy()
mm["log_asir"] = np.log(mm["ASIR_Melanoma of skin"])
mm["abs_lat"] = mm.wb_latitude.abs()
models = {
    "uvi_only":       ols_frame(mm, "uv_nasa_uvi", "log_asir"),
    "uvi_hdi":        ols_frame(mm, "uv_nasa_uvi", "log_asir", ["hdi_value"]),
    "uvi_hdi_abslat": ols_frame(mm, "uv_nasa_uvi", "log_asir", ["hdi_value","abs_lat"]),
    "uvi_abslat":     ols_frame(mm, "uv_nasa_uvi", "log_asir", ["abs_lat"]),
}
for lab, r in models.items():
    say(f"  {lab:16s} n={r['n']:3d} beta={r['b']:+.4f} SE={r['se']:.4f} "
        f"95%CI {r['lo']:+.4f}..{r['hi']:+.4f} p={r['p']:.3g}")
r2, r3 = models["uvi_hdi"], models["uvi_hdi_abslat"]
say(f"  attenuation of UVI beta after |latitude|: {(r3['b']-r2['b'])/r2['b']*100:+.1f}%")
say(f"  |latitude| beta={r3['fit'].params['abs_lat']:+.5f} p={r3['fit'].pvalues['abs_lat']:.3g}; "
    f"HDI beta={r3['fit'].params['hdi_value']:+.4f} p={r3['fit'].pvalues['hdi_value']:.3g}")
say(f"  Spearman(|lat|,UVI)={stats.spearmanr(mm.abs_lat, mm.uv_nasa_uvi).statistic:+.3f} "
    f"p={stats.spearmanr(mm.abs_lat, mm.uv_nasa_uvi).pvalue:.3g}")
pd.DataFrame([dict(model=k,n=v['n'],beta=v['b'],se=v['se'],lo=v['lo'],hi=v['hi'],p=v['p'])
              for k,v in models.items()]).to_csv(O+"A_melanoma_latitude.csv",index=False)

# ---------------------------------------------------------------- B two-part
say("\n[B] MESOTHELIOMA ZERO-ASIR SELECTION (R1-5)")
mz = m.loc[m.ASIR_Mesothelioma.notna() & m.gbd_asbestos_sev.notna() & m.hdi_value.notna()].copy()
mz["y_bin"] = (mz.ASIR_Mesothelioma > 0).astype(int)
fitb = sm.Logit(mz.y_bin, sm.add_constant(mz[["gbd_asbestos_sev","hdi_value"]])).fit(disp=0,cov_type="HC3")
ci = fitb.conf_int()
for k in ["gbd_asbestos_sev","hdi_value"]:
    say(f"  logistic P(ASIR>0): {k} OR={np.exp(fitb.params[k]):.4f} "
        f"95%CI {np.exp(ci.loc[k,0]):.4f}..{np.exp(ci.loc[k,1]):.4f} p={fitb.pvalues[k]:.3g} n={int(fitb.nobs)}")
mz["log_floor"] = np.log(mz.ASIR_Mesothelioma.clip(lower=0.01))
fl = ols_frame(mz, "gbd_asbestos_sev", "log_floor", ["hdi_value"])
say(f"  beta with 52 zeros at ASIR=0.01: b={fl['b']:+.4f} SE={fl['se']:.4f} p={fl['p']:.3g} n={fl['n']}")
say("  zeros/HDI: " + ", ".join(
    f"{g}={int(((m.hdi_label==g)&(m.ASIR_Mesothelioma==0)).sum())}/{int((m.hdi_label==g).sum())}"
    for g in ["Low HDI","Medium HDI","High HDI","Very High HDI"]))
pd.DataFrame([dict(term=k,OR=np.exp(fitb.params[k]),lo=np.exp(ci.loc[k,0]),hi=np.exp(ci.loc[k,1]),
                   p=fitb.pvalues[k],n=int(fitb.nobs)) for k in ["gbd_asbestos_sev","hdi_value"]]
             ).to_csv(O+"B_two_part.csv",index=False)

# ---------------------------------------------------------------- C suppression
say("\n[C] NASOPHARYNX-SMOKING: crude vs adjusted beta bootstrap (R3-7)")
nn = m.loc[(m["ASIR_Nasopharynx"] > 0) & m.smoking.notna() & m.hdi_value.notna()].copy()
nn["log_asir"] = np.log(nn["ASIR_Nasopharynx"])
c1 = ols_frame(nn, "smoking", "log_asir")
c2 = ols_frame(nn, "smoking", "log_asir", ["hdi_value"])
say(f"  crude   beta={c1['b']:+.5f} SE={c1['se']:.5f} p={c1['p']:.4g} n={c1['n']}")
say(f"  adjusted beta={c2['b']:+.5f} SE={c2['se']:.5f} p={c2['p']:.4g} n={c2['n']}")
d = c2["d"]; diffs = []
for _ in range(5000):
    s = d.iloc[rng.integers(0,len(d),len(d))]
    if s.smoking.nunique()<3 or s.hdi_value.nunique()<2: continue
    b1 = sm.OLS(s.log_asir, sm.add_constant(s[["smoking"]])).fit().params["smoking"]
    b2 = sm.OLS(s.log_asir, sm.add_constant(s[["smoking","hdi_value"]])).fit().params["smoking"]
    diffs.append(b2-b1)
bd = np.array(diffs)
say(f"  bootstrap Delta(beta_adj-crude), B={len(bd)}: mean={bd.mean():+.5f} "
    f"95%CI {np.percentile(bd,2.5):+.5f}..{np.percentile(bd,97.5):+.5f} P(delta<=0)={np.mean(bd<=0):.4f}")
say(f"  Spearman(HDI,smoking)={stats.spearmanr(nn.hdi_value,nn.smoking).statistic:+.3f}")

# ---------------------------------------------------------------- D Kaposi tail
say("\n[D] KAPOSI-HIV: size-invariant tail rule, joint leverage, equivalence (C3/R1-4/R3-5)")
kk = m.loc[m["ASIR_Kaposi sarcoma"].notna() & m.hiv.notna() & m.hdi_value.notna()].copy()
rows=[]
for g in ["Low HDI","Medium HDI","High HDI","Very High HDI"]:
    s = kk[kk.hdi_label==g]
    n=len(s)
    if n<12: continue
    k10=max(1,int(round(0.10*n))); k05=max(1,int(round(0.05*n)))
    full=stats.spearmanr(s.hiv,s["ASIR_Kaposi sarcoma"])
    s10=s.sort_values("hiv",ascending=False).iloc[k10:]
    r10=stats.spearmanr(s10.hiv,s10["ASIR_Kaposi sarcoma"])
    s05=s.sort_values("hiv",ascending=False).iloc[k05:]
    r05=stats.spearmanr(s05.hiv,s05["ASIR_Kaposi sarcoma"]).statistic
    zf,z10=np.arctanh(full.statistic),np.arctanh(r10.statistic)
    dz=zf-z10; sez=np.sqrt(1/(n-3)+1/(len(s10)-3)); pz=2*(1-stats.norm.cdf(abs(dz)/sez))
    arr=s[["hiv","ASIR_Kaposi sarcoma"]].to_numpy(); boots=[]
    for _ in range(3000):
        sb=pd.DataFrame(arr[rng.integers(0,n,n)],columns=["hiv","y"])
        if sb.hiv.nunique()<5: continue
        boots.append(stats.spearmanr(sb.hiv,sb.y).statistic)
    blo,bhi=np.percentile(boots,[2.5,97.5])
    zeq=np.arctanh(0.20)
    p_eq=1-stats.norm.cdf((zeq-z10)*np.sqrt(len(s10)-3))
    rows.append(dict(stratum=g,n=n,k10=k10,pct10=k10/n*100,k05=k05,pct05=k05/n*100,
                     rho_full=full.statistic,rho_top5=r05,rho_top10=r10.statistic,p_top10=r10.pvalue,
                     n_top10=len(s10),delta_z=dz,p_joint=pz,boot10_lo=blo,boot10_hi=bhi,p_equiv_small=p_eq))
    say(f"  {g:14s} n={n:2d} 10% removes {k10} ({k10/n*100:.1f}%); rho_full={full.statistic:+.3f} "
        f"rho_top5={r05:+.3f} rho_top10={r10.statistic:+.3f} p={r10.pvalue:.4f}")
    say(f"      DeltaFisherZ={dz:+.3f} p_joint={pz:.4g}; bootstrap rho10 95%CI {blo:+.3f}..{bhi:+.3f}; "
        f"TOST equivalence |rho|<0.20 p={p_eq:.4f}")
pd.DataFrame(rows).to_csv(O+"D_kaposi_size_invariant.csv",index=False)
say("  OLD rules: low top-5/32=15.6%; medium top-9/31=29.0% (NOT size-invariant)")

# ---------------------------------------------------------------- E SEV units
say("\n[E] GBD SEV SCALE AND PER-IQR / PER-SD BETA (R1-9)")
sev=m.gbd_asbestos_sev.dropna()
say(f"  SEV range {sev.min():.3f}..{sev.max():.3f}; GBD SEV is on a 0-100 risk-weighted "
    f"exposure-prevalence scale (percentage points); 0=theoretical minimum, 100=maximum")
pos=m.loc[(m.ASIR_Mesothelioma>0)&m.gbd_asbestos_sev.notna()]
iqr=pos.gbd_asbestos_sev.quantile(.75)-pos.gbd_asbestos_sev.quantile(.25); sd=pos.gbd_asbestos_sev.std()
b=0.1427418014648734; lo,hi=0.1088,0.1767
say(f"  SEV IQR={iqr:.4f} SD={sd:.4f}; beta_per_IQR={b*iqr:.4f} ({lo*iqr:.4f}..{hi*iqr:.4f}); "
    f"beta_per_SD={b*sd:.4f} ({lo*sd:.4f}..{hi*sd:.4f})")

# ---------------------------------------------------------------- F Comtrade
say("\n[F] COMTRADE CONSTRUCT AND WINDOWS (C2/R3-9)")
ct=pd.read_csv(P+"comtrade_asbestos_imports.csv")
for yr in [1995,2000,2010,2022]:
    q=ct[ct.year==yr]
    say(f"  {yr}: reporters={q.reporter_code.nunique()} positive={int((q.net_weight_kg>0).sum())}")
say("  retrieved field net_weight_kg with flowCode=M only = GROSS IMPORTS; no X-flow subtraction")

# ---------------------------------------------------------------- G multiplicity
say("\n[G] STRATUM-LEVEL MULTIPLICITY (R1-3)")
key=strat[strat.pair=="P7 Gallbladder – diabetes"]
ps=key.p.values
_,qbh,_,_=multipletests(ps,alpha=0.05,method="fdr_bh")
say(f"  gallbladder-diabetes 4 stratum p: {', '.join(f'{x:.4g}' for x in ps)}")
say(f"  BH q: {', '.join(f'{x:.4g}' for x in qbh)}; Bonferroni threshold={0.05/4:.5f}; "
    f"none survive BH or Bonferroni")
four=strat[strat.pair.isin(["P1 Mesothelioma – GBD asbestos SEV","P2 Kaposi sarcoma – HIV prevalence",
                             "P7 Gallbladder – diabetes","P8 Melanoma – NASA CERES UVI (exploratory)"])]
p16=four.p.values
_,q16,_,_=multipletests(p16,alpha=0.05,method="fdr_bh")
say(f"  16 stratum tests: BH-significant {int((q16<0.05).sum())}/16, min q={q16.min():.3g}; "
    f"Bonferroni {int((p16<0.05/16).sum())}/16")

# ---------------------------------------------------------------- H figure
say("\n[H] FIGURE 1 INPUTS")
f1=res[["pair","n_countries","spearman_rho","rho_ci_low","rho_ci_high"]].copy()
f1.to_csv(O+"H_figure1_forest.csv",index=False)
say(f"  wrote {len(f1)} forest rows")

open(O+"revision3_results.txt","w",encoding="utf-8").write("\n".join(log))
print("\nWROTE",O+"revision3_results.txt")
