import json, matplotlib, textwrap
matplotlib.use("Agg")
import matplotlib.pyplot as plt
s=json.load(open("stats.json"))
plt.rcParams.update({"font.size":9,"axes.titlesize":11,"figure.facecolor":"white"})
AMBER="#d97706"; TEAL="#0f766e"; DARK="#262626"
def wrap(name, width=30):
    return "\n".join(textwrap.wrap(name, width=width))
yrs=sorted(s["by_fiscal_year"].keys())
fig,ax=plt.subplots(figsize=(9,4.6)); ax.bar(yrs,[s["by_fiscal_year"][y]["dollars"]/1e6 for y in yrs],color=DARK)
ax.set_ylabel("Expenditures, $ millions"); ax.set_xlabel("Fiscal_Year as recorded in the schedule")
ax.set_title("State grant expenditures by fiscal year (basis: Expenditures_Distributions, all rows)",fontsize=10)
plt.tight_layout(); plt.savefig("charts/chart_fiscal_year.png",dpi=160); plt.close()
d=s["grantors"]["top10"][::-1]
fig,ax=plt.subplots(figsize=(10,6.4)); ax.barh([wrap(x["name"]) for x in d],[x["dollars"]/1e6 for x in d],color=TEAL)
ax.set_xlim(0, max(x["dollars"] for x in d)/1e6*1.22)
ax.set_xlabel("Expenditures, $ millions (basis: Expenditures_Distributions, all rows)"); ax.set_title("Top 10 grantor name strings as recorded (variants not merged)",fontsize=10)
for i,x in enumerate(d): ax.text(x["dollars"]/1e6+1,i,f'{x["share_pct"]:.2f}%',va="center",fontsize=8)
plt.tight_layout(); plt.savefig("charts/chart_grantors_top10.png",dpi=160); plt.close()
d=s["departments"]["top10"][::-1]
fig,ax=plt.subplots(figsize=(10,6.4)); ax.barh([wrap(x["name"]) for x in d],[x["dollars"]/1e6 for x in d],color=AMBER)
ax.set_xlim(0, max(x["dollars"] for x in d)/1e6*1.22)
ax.set_xlabel("Expenditures, $ millions (basis: Expenditures_Distributions, all rows)"); ax.set_title("Top 10 department name strings as recorded (variants not merged)",fontsize=10)
for i,x in enumerate(d): ax.text(x["dollars"]/1e6+1,i,f'{x["share_pct"]:.2f}%',va="center",fontsize=8)
plt.tight_layout(); plt.savefig("charts/chart_departments_top10.png",dpi=160); plt.close()
d=sorted(s["passthrough_by_top_grantors"], key=lambda x: x["passthrough_share_pct"])
fig,ax=plt.subplots(figsize=(10,6.4)); ax.barh([wrap(x["grantor"]) for x in d],[x["passthrough_share_pct"] for x in d],color=TEAL)
ax.set_xlim(0, 2.3)
ax.set_xlabel("Passed through, % of that grantor string's expenditures\n(parsed string field; blanks = no amount recorded)",fontsize=8)
ax.set_title("Pass-through share by grantor, top 10 grantors by expenditures",fontsize=10)
plt.tight_layout(); plt.savefig("charts/chart_passthrough_by_grantor.png",dpi=160); plt.close()
print("charts done")
