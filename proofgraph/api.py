"""Local read-only HTTP interface and stdio JSON-RPC subset for MCP clients."""
import argparse
import json
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
from proofgraph.discovery import build,search
from proofgraph.intelligence import rank_gaps

def load():
    return tuple(json.loads(Path(p).read_text()) for p in ("records/registry.json","records/catalogue.json","records/dependencies.json"))

def query(q):
    registry,catalogue,_=load()
    with sqlite3.connect(":memory:") as db:
        build(db,registry,catalogue)
        return search(db,q)

def gaps():
    registry,_,deps=load()
    return rank_gaps(registry,deps)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlsplit(self.path)
        if u.path=="/search":
            data=query(parse_qs(u.query).get("q",[""])[0][:512])
        elif u.path=="/gaps":
            data=gaps()
        elif u.path=="/registry":
            data=load()[0]
        else:
            self.send_error(404);return
        body=json.dumps(data).encode()
        self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)

TOOLS=[{"name":"search_claims","description":"Retrieve unverified candidate mathematical claims","inputSchema":{"type":"object","properties":{"query":{"type":"string"}},"required":["query"],"additionalProperties":False}},{"name":"research_gaps","description":"List proposed mathematical dependencies","inputSchema":{"type":"object","properties":{},"additionalProperties":False}}]

def rpc(msg):
    method=msg.get("method")
    if "id" not in msg:
        return None
    response={"jsonrpc":"2.0","id":msg["id"]}
    try:
        if method=="initialize":
            response["result"]={"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":"proofgraph","version":"0.1.0"}}
        elif method=="ping":
            response["result"]={}
        elif method=="tools/list":
            response["result"]={"tools":TOOLS}
        elif method=="tools/call":
            p=msg["params"];args=p.get("arguments",{})
            if p["name"]=="search_claims":
                value=query(args["query"][:512])
            elif p["name"]=="research_gaps":
                value=gaps()
            else:
                raise ValueError("unknown tool")
            response["result"]={"content":[{"type":"text","text":json.dumps(value)}]}
        else:
            response["error"]={"code":-32601,"message":"Method not found"}
    except (KeyError,ValueError,TypeError):
        response["error"]={"code":-32602,"message":"Invalid params"}
    return response

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--stdio",action="store_true");p.add_argument("--port",type=int,default=8765);a=p.parse_args()
    if a.stdio:
        for line in sys.stdin:
            try:
                result=rpc(json.loads(line))
            except (ValueError,AttributeError):
                result={"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Parse error"}}
            if result is not None:
                print(json.dumps(result),flush=True)
    else:
        ThreadingHTTPServer(("127.0.0.1",a.port),Handler).serve_forever()
if __name__=="__main__":
    main()
