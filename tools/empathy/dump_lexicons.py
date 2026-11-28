# Dump every list/regex the five registered criteria use, straight from the Python source of truth.
import json, empathy_eval as E, profiles as P
keys = ["PRACTITIONER_TERMS","UNGLAMOROUS_REALITY","MARKETING_SPEAK","TRIVIALIZING","DEPLOYMENT_CONTEXT",
        "TRIVIALIZING_IN_CONTEXT","LIMITS_CONTEXT","HONESTY_IN_CONTEXT","BURNED_BEFORE","FEARMONGERING",
        "MANUFACTURED_URGENCY","OVER_EXPLAINING","AUDIENCE_SEGMENTATION","ORG_CONTEXT","HONESTY_MARKERS",
        "QUANT_PATTERNS","GENERAL_ROLE_ALTS","SECURITY_ROLE_ALTS","PRIORITY_PATHS","PROBE_PATHS"]
out = {k: getattr(E, k) for k in keys}
out["_BUILTIN_SECURITY_LABELS"] = list(E._BUILTIN_SECURITY_LABELS)
out["PROFILES"] = {k: v for k, v in P.PROFILES.items() if k != "security"}
out["VERSION"] = E.__version__
json.dump(out, open("lexicons.json","w"), indent=0)
print(E.__version__, {k: len(v) for k, v in out.items() if isinstance(v, list)})
