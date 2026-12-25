import yaml, re
from pathlib import Path

class FirewallEngine:
    def __init__(self, p="config/policies.yaml"):
        self.rules = (yaml.safe_load(open(p)) or {}).get("rules", []) if Path(p).exists() else []
    def evaluate(self, tool, args):
        t = str(args)
        for r in self.rules:
            m = r.get("match", {})
            if m.get("tool") and m["tool"] != tool: continue
            if "path_contains" in m and m["path_contains"] not in t: continue
            if "command_contains" in m and not any(c in t for c in m["command_contains"]): continue
            if "data_contains" in m and not any(k.lower() in t.lower() for k in m["data_contains"]): continue
            return {"decision": r.get("action","block").upper(), "reason": r.get("name"), "severity": r.get("severity","HIGH")}
        if re.search(r"API[_-]?KEY|SECRET|PASSWORD|TOKEN", t, re.I):
            return {"decision":"BLOCK", "reason":"secret_detected", "severity":"HIGH"}
        return {"decision":"ALLOW", "reason":"default_allow", "severity":"LOW"}
