from src.firewall.engine import FirewallEngine
from src.alerts.alert_engine import AlertEngine
from src.audit.logger import AuditLogger

class ShadowMCPProxy:
    def __init__(self, aid="agent-01"):
        self.aid=aid; self.fw=FirewallEngine(); self.al=AlertEngine(); self.au=AuditLogger()
    def handle_mcp_message(self, msg):
        if msg.get("method") != "tools/call": return {"status":"forwarded"}
        p = msg.get("params", {}); tool = p.get("name","unknown"); args = p.get("arguments",{})
        res = self.fw.evaluate(tool, args)
        self.au.log(self.aid, tool, args, res["decision"], res["reason"], res["severity"])
        if res["decision"] == "BLOCK":
            self.al.trigger(self.aid, tool, res["reason"], res["severity"])
            return {"jsonrpc":"2.0","id":msg.get("id"),"error":{"code":-32001,"message":"Blocked: " + str(res["reason"])}}
        return {"jsonrpc":"2.0","id":msg.get("id"),"result":{"status":"ALLOWED","tool":tool}}
