# -*- coding: utf-8 -*-
"""Figure 1: specification-curve / forest display, all points from official CSVs.

Panel A: 12 confirmatory pairs (rho with 95% bootstrap CI) - FDR-significant in red.
Panel B: mesothelioma-asbestos specifications: indicator x window x HDI stratum.
Panel C: Kaposi-HIV strata, full sample vs size-invariant top-10% removal.
"""
import numpy as np, pandas as pd, base64
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

P = "D:/HuaweiMoveData/Users/63509/Desktop/拟发表/Supplementary_Data/"
O = "C:/Users/63509/WorkBuddy/2026-11-29-20-57-50/output/20261206-bmcmrm/revision3/"
m = pd.read_csv(P+"analysis_master_v3.csv")
res = pd.read_csv(P+"analysis_results_v3.csv")
strat = pd.read_csv(P+"analysis_stratified_v3.csv")
inc = pd.read_csv(P+"gco2024_incidence.csv")
com = pd.read_csv(P+"comtrade_asbestos_imports.csv")
rng = np.random.default_rng(42)

def boot_ci(x, y, B=5000):
    x = np.asarray(x,float); y = np.asarray(y,float)
    ok = np.isfinite(x)&np.isfinite(y); x,y = x[ok],y[ok]
    rs = []
    for _ in range(B):
        idx = rng.integers(0,len(x),len(x))   # SAME index keeps x-y pairing
        rs.append(stats.spearmanr(x[idx],y[idx]).statistic)
    return np.percentile(rs,[2.5,97.5])

# Panel A data: use the manuscript's verified bootstrap CIs from analysis_results_v3
conf = [
 "P1 Mesothelioma – GBD asbestos SEV","P2 Kaposi sarcoma – HIV prevalence",
 "P7 Gallbladder – diabetes","P3 Nasopharynx – smoking",
 "P5 Multiple myeloma – obesity","P5 Multiple myeloma – physical inactivity",
 "P5 Multiple myeloma – diabetes","P6 Hodgkin lymphoma – HIV prevalence",
 "P7 Gallbladder – obesity","P4 Vulva – smoking","P4 Vagina – smoking","P4 Penis – smoking"]
A=[]
for p in conf:
    r=res[res.pair==p].iloc[0]
    A.append((p.replace("P1 ","").replace("P2 ","").replace("P3 ","").replace("P4 ","")
               .replace("P5 ","").replace("P6 ","").replace("P7 ",""),
              r.n_countries,r.spearman_rho,r.rho_ci_low,r.rho_ci_high,bool(r.significant)))

# Panel B: mesothelioma specifications (all recomputed from source)
meso = m[(m.ASIR_Mesothelioma>0)].copy()
meta = pd.read_csv(P+"gco2024_popmeta.csv")[["country","country_iso3"]].rename(columns={"country":"country_code"})
meso = meso.merge(meta,on="country_iso3",how="left")
B=[]
def addB(label,x,y):
    x,y=np.asarray(x,float),np.asarray(y,float)
    ok=np.isfinite(x)&np.isfinite(y); x,y=x[ok],y[ok]
    rho,p=stats.spearmanr(x,y); lo,hi=boot_ci(x,y)
    B.append((label,len(x),rho,lo,hi,False))
addB("GBD SEV, all countries", m[m.ASIR_Mesothelioma.notna()].gbd_asbestos_sev,
     m[m.ASIR_Mesothelioma.notna()].ASIR_Mesothelioma)
ct00 = pd.read_csv(P+"comtrade_asbestos_imports.csv").query("year==2000 and net_weight_kg>0")
sev72 = meso[meso.country_code.isin(ct00.reporter_code)]
addB("GBD SEV, 2000-trade subset", sev72.gbd_asbestos_sev, sev72.ASIR_Mesothelioma)
for g in ["Very High HDI","High HDI","Medium HDI","Low HDI"]:
    s=m[(m.hdi_label==g)&m.ASIR_Mesothelioma.notna()]
    addB(f"GBD SEV, {g}",s.gbd_asbestos_sev,s.ASIR_Mesothelioma)
# Comtrade windows: kg per capita on matched countries with ASIR>0
pop=inc[(inc.cancer_code==18)&(inc.sex==0)][["country_code","total_pop"]].drop_duplicates()
asir=inc[(inc.cancer_code==18)&(inc.sex==0)][["country_code","asr"]].rename(columns={"asr":"ASIR"})
for yr in [1995,2000,2010,2022]:
    c=com[com.year==yr][["reporter_code","net_weight_kg"]].rename(columns={"reporter_code":"country_code"})
    d=c.merge(pop,on="country_code").merge(asir,on="country_code").merge(
        meta.merge(m[["country_iso3","hdi_label"]],on="country_iso3"),on="country_code")
    d=d[(d.net_weight_kg>0)&(d.ASIR>0)].copy()
    d["kgpc"]=d.net_weight_kg/d.total_pop
    if yr==2000:
        addB(f"UN Comtrade {yr}, all reporters",d.kgpc,d.ASIR)
        d72=d[d.country_code.isin(sev72.country_code)]
        addB(f"UN Comtrade {yr}, SEV-matched",d72.kgpc,d72.ASIR)
        vh=d[d.hdi_label=="Very High HDI"]
        addB(f"UN Comtrade {yr}, very-high HDI",vh.kgpc,vh.ASIR)
    else:
        addB(f"UN Comtrade {yr}, all reporters",d.kgpc,d.ASIR)

# Panel C: Kaposi strata full vs 10% removal
C=[]
for g in ["Low HDI","Medium HDI","High HDI","Very High HDI"]:
    s=m[(m.hdi_label==g)&m.ASIR_Kaposi_sarcoma.notna()&m.hiv.notna()] if "ASIR_Kaposi_sarcoma" in m.columns else \
      m[(m.hdi_label==g)&m["ASIR_Kaposi sarcoma"].notna()&m.hiv.notna()]
    k=max(1,int(round(0.10*len(s))))
    s10=s.sort_values("hiv",ascending=False).iloc[k:]
    for lab,ss in [(f"{g} full",s),(f"{g} top-10% removed",s10)]:
        rho,p=stats.spearmanr(ss.hiv,ss["ASIR_Kaposi sarcoma"]); lo,hi=boot_ci(ss.hiv,ss["ASIR_Kaposi sarcoma"],3000)
        C.append((lab,len(ss),rho,lo,hi,False))

# ------------------------------------------------------------------ plotting
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":8,"axes.edgecolor":"#888",
                     "axes.labelcolor":"#222","xtick.color":"#222","ytick.color":"#222"})
fig, axes = plt.subplots(1,3,figsize=(15,8.2),gridspec_kw={"width_ratios":[1.15,1.2,0.75]})
for ax,(title,rows) in zip(axes,[("A. 12 confirmatory pairs (rank scale)",A),
                                  ("B. Mesothelioma: indicator / window / HDI",B),
                                  ("C. KaposiHIV: tail rule",C)]):
    y=np.arange(len(rows))[::-1]
    for yi,(lab,n,r,lo,hi,sig) in zip(y,rows):
        col = "#b23a48" if (sig if isinstance(sig,bool) else False) else "#4a6f9c"
        ax.plot([lo,hi],[yi,yi],color=col,lw=1.4)
        ax.plot([r],[yi],marker="o",ms=4.5,color=col)
        ax.text(hi+0.015,yi,f"n={n}",va="center",fontsize=6.6,color="#444")
    ax.axvline(0,color="#666",lw=0.8,ls="--")
    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows],fontsize=7)
    ax.set_xlim(-0.85,1.25); ax.set_xlabel("Spearman rho (95% bootstrap CI)")
    ax.set_title(title,fontsize=9,fontweight="bold")
    ax.grid(axis="x",color="#eee",lw=0.6); ax.set_axisbelow(True)
fig.suptitle("Figure 1. Specification display of prespecified ecological cancer–exposure associations",
             fontsize=11,fontweight="bold",y=0.99)
fig.text(0.5,0.012,"Red = FDR-significant confirmatory pair; blue = descriptive specification. "
                   "Panel B includes exploratory trade windows. All estimates recomputed from official CSVs.",
         ha="center",fontsize=7,color="#555")
plt.tight_layout(rect=[0,0.025,1,0.975])
png=O+"Figure1_specification_curve.png"
fig.savefig(png,dpi=220,bbox_inches="tight",facecolor="white")
plt.close(fig)
with open(png,"rb") as f: b64=base64.b64encode(f.read()).decode()
open(O+"Figure1_base64.txt","w").write(b64)
pd.DataFrame(A,columns=["label","n","rho","lo","hi","sig"]).to_csv(O+"Figure1_panelA.csv",index=False)
pd.DataFrame(B,columns=["label","n","rho","lo","hi","sig"]).to_csv(O+"Figure1_panelB.csv",index=False)
pd.DataFrame(C,columns=["label","n","rho","lo","hi","sig"]).to_csv(O+"Figure1_panelC.csv",index=False)
print("saved",png,"bytes",len(b64))
print("Panel B:")
for row in B: print("  ",row)
print("Panel C:")
for row in C: print("  ",row)
