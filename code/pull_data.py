import requests, json, time, csv, os
BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Schedule_of_State_Grant_Awards__2015_Present_view/FeatureServer/0"
FIELDS = ["OBJECTID","Fiscal_Year","Program_Title","Contract_Number","Grant_Period","Expenditures_Distributions","Amounts_Passed_Through_to_Subre","Grantor","Department_Code","Department_Name"]
s = requests.Session()
def get(url, params, tries=5):
    for i in range(tries):
        try:
            r = s.get(url, params=params, timeout=120); r.raise_for_status()
            j = r.json()
            if "error" in j: raise RuntimeError(str(j["error"]))
            return j
        except Exception:
            if i == tries-1: raise
            time.sleep(2*(i+1))
cnt = get(BASE+"/query", {"where":"1=1","returnCountOnly":"true","f":"json"})["count"]
print("server count", cnt, flush=True)
os.makedirs("data", exist_ok=True)
rows = 0; offset = 0
with open("data/state_grants_raw.csv","w",newline="",encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader()
    while True:
        j = get(BASE+"/query", {"where":"1=1","outFields":",".join(FIELDS),"orderByFields":"OBJECTID","resultOffset":offset,"resultRecordCount":2000,"f":"json"})
        feats = j.get("features", [])
        if not feats: break
        for f in feats:
            a = f["attributes"]; w.writerow({k: a.get(k) for k in FIELDS})
        rows += len(feats); offset += len(feats)
        if len(feats) < 2000: break
json.dump({"server_count":cnt,"pulled":rows,"source":BASE,"fields":FIELDS,"snapshot_date":"2026-12-11"}, open("data/pull_log.json","w"), indent=1)
print("done server", cnt, "pulled", rows)
