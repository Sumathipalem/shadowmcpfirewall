import json
from datetime import datetime, timezone
from pathlib import Path

class AlertEngine:
    def __init__(self, p="logs/alerts.jsonl"):
        self.p = Path(p); self.p.parent.mkdir(exist_ok=True, parents=True)
    def trigger(self, aid, tool, reason, sev):
        a = {"timestamp": datetime.now(timezone.utc).isoformat(), "agent_id": aid, "tool": tool, "reason": reason, "severity": sev}
        open(self.p, "a").write(json.dumps(a)+"\n")
        print(f"[ALERT][{sev}] agent={aid} tool={tool} reason={reason}")
