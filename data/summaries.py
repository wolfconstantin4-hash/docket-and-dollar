"""Plain-English summaries for large decisions. Files data/summaries/summaries-NN.py each define
ISSUES (key -> bullets), ROE_WHY (key -> text) and SRC (key -> (label, url)). Key = docket, or "STATE|date" when the docket is "n/s".
Later files win over earlier ones."""
import os, runpy
ISSUES, ROE_WHY, SRC = {}, {}, {}
_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "summaries")
for _f in sorted(os.listdir(_d)):
    if _f.endswith(".py"):
        _m = runpy.run_path(os.path.join(_d, _f))
        ISSUES.update(_m.get("ISSUES", {})); ROE_WHY.update(_m.get("ROE_WHY", {})); SRC.update(_m.get("SRC", {}))
