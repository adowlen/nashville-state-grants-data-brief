import csv, json, statistics
from collections import defaultdict
rows=0; total=0.0; pt_total=0.0; pt_parsed=0
by_grantor=defaultdict(float); by_dept=defaultdict(float); by_year=defaultdict(float); exps=[]
with open("data/state_grants_raw.csv", newline="", encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        rows+=1
        e=float(r["Expenditures_Distributions"] or 0); total+=e; exps.append(e)
        by_grantor[r["Grantor"] or "<BLANK>"]+=e; by_dept[r["Department_Name"] or "<BLANK>"]+=e; by_year[r["Fiscal_Year"] or "<BLANK>"]+=e
        s=(r["Amounts_Passed_Through_to_Subre"] or "").strip().replace(",","").replace("$","")
        if s:
            try: pt_total+=float(s); pt_parsed+=1
            except: pass
stats=json.load(open("stats.json"))
top_g=max(by_grantor.items(), key=lambda kv: kv[1]); top_d=max(by_dept.items(), key=lambda kv: kv[1])
checks={
 "rows_match": rows==stats["rows"]==734,
 "total_close": abs(total-stats["total_expenditures_dollars"])<1.0,
 "passthrough_total_close": abs(pt_total-stats["passthrough"]["total_parsed_dollars"])<1.0,
 "top_grantor_match": top_g[0]==stats["grantors"]["top10"][0]["name"] and abs(top_g[1]-stats["grantors"]["top10"][0]["dollars"])<1.0,
 "top_department_match": top_d[0]==stats["departments"]["top10"][0]["name"] and abs(top_d[1]-stats["departments"]["top10"][0]["dollars"])<1.0,
 "median_close": abs(statistics.median(exps)-stats["expenditures"]["median"])<0.01,
 "year_sum_close": abs(sum(by_year.values())-total)<1.0,
 "passthrough_share_close": abs(pt_total/total*100-stats["passthrough"]["share_of_total_expenditures_pct"])<0.05,
}
out={"checks":checks,"all_pass":all(checks.values()),"recomputed":{"rows":rows,"total":round(total,2),"passthrough_total":round(pt_total,2),"top_grantor":top_g[0],"top_department":top_d[0],"median":statistics.median(exps)}}
json.dump(out, open("data/verify_independent_output.json","w"), indent=1)
print(json.dumps(out, indent=1))
