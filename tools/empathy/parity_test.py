"""Run empathy_eval.py and the JS port on the same files; every score, finding and evidence term must match."""
import json, subprocess, sys, os, tempfile
SETS = [["fixtures/a_home.html", "fixtures/a_platform.html"], ["fixtures/b_home.html"],
        ["fixtures/a_home.html", "fixtures/a_platform.html", "fixtures/b_home.html"]]
PROFILES = ["security", "devtools", "engineering"]
def py(files, prof):
    out = tempfile.mktemp(suffix=".json")
    args = [sys.executable, "empathy_eval.py", "--quiet", "--profile", prof, "--json", out] + sum([["--file", f] for f in files], [])
    subprocess.run(args, check=True, capture_output=True, env={**os.environ, "NO_COLOR": "1"})
    return json.load(open(out))
def js(files, prof):
    return json.loads(subprocess.run(["node", "run_js.js", prof] + files, check=True, capture_output=True, text=True).stdout)
def flat(r):
    rows = [("total", r["total_score"]), ("grade", r["grade"]), ("words", [p["words"] for p in r["pages_analyzed"]]),
            ("title", [p["title"] for p in r["pages_analyzed"]])]
    for c in r["criteria"]:
        rows.append((c["key"], c["score_out_of_10"]))
        for f in c["findings"]:
            rows.append((c["key"] + "/" + f["label"], (f["kind"], f["detail"], [(e["term"], e["count"], e["snippet"]) for e in f["evidence"]])))
    rows.append(("fixes", [(round(x["priority"], 2), x["recommendation"]) for x in r["priority_fixes"]]))
    return rows
bad = 0; n = 0
for prof in PROFILES:
    for files in SETS:
        a, b = flat(py(files, prof)), flat(js(files, prof)); n += 1
        diffs = [(x, y) for x, y in zip(a, b) if x != y] + ([("length", (len(a), len(b)))] if len(a) != len(b) else [])
        tag = f"{prof:<11} {', '.join(os.path.basename(f) for f in files)}"
        if diffs:
            bad += 1; print("DIFF", tag)
            for x, y in diffs[:6]: print("   py:", str(x)[:300], "\n   js:", str(y)[:300])
        else:
            print("same", tag, "total", a[0][1])
print(f"\n{n - bad}/{n} identical")
sys.exit(1 if bad else 0)
