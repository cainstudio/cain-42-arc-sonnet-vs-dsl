#!/usr/bin/env python3
import json, sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]; res=json.loads((H/"RESULT.json").read_text())
    rows=[json.loads(l) for l in (H/"sonnet_rows.jsonl").read_text().splitlines()]
    e=json.loads((H/"e280_subset.json").read_text())
    if len(rows)!=150: f.append("rows")
    if res["sonnet"]["parseable"]!=sum(1 for r in rows if r["prediction"] is not None): f.append("parseable")
    if res["sonnet"]["answered"]!=sum(1 for r in rows if not r["error"]): f.append("answered")
    if res["sonnet"]["correct"]!=29: f.append("correct must be 29")
    if res["e280_dsl"]["solved"]!=e["e280_solved_in_subset"]: f.append("e280")
    if res["status"]!="DESCRIPTIVE_NOT_A_BENCHMARK": f.append("status")
    print(json.dumps({"sonnet_parseable":res["sonnet"]["parseable"],"sonnet_correct":res["sonnet"]["correct"],
                      "e280_solved":res["e280_dsl"]["solved"],"paired_e280":res["paired"]["e280_solved_on_parseable"],
                      "status":res["status"],"fails":f},indent=1))
    print("PASS" if not f else "FAIL"); return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
