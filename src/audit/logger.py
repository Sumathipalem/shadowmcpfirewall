import json, hashlib
from datetime import datetime, timezone
from pathlib import Path

class AuditLogger:
    def __init__(self, p="logs/audit.jsonl"):
        self.p = Path(p); self.p.parent.mkdir(exist_ok=True, parents=True)
    def log(self, aid, tool, args, dec, reason, sev):
        h = hashlib.sha256(str(args).encode()).hexdigest()[:12]
        r = {"timestamp": datetime.now(timezone.utc).isoformat(), "agent_id": aid, "tool": tool, "args_hash": h, "decision": dec, "reason": reason, "severity": sev}
        open(self.p, "a").write(json.dumps(r)+"\n")
