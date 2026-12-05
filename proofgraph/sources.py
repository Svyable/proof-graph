"""Bounded metadata acquisition from known public origins. Never execute input."""
import argparse
import hashlib
import json
import re
from urllib.parse import quote,urlencode
from urllib.request import Request,build_opener,HTTPRedirectHandler

MAX_BYTES=2*1024*1024
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def fetch(url):
    # Public endpoints only; callers construct fixed-origin URLs below.
    with build_opener(NoRedirect()).open(Request(url,headers={"User-Agent":"Svyable-ProofGraph/0.1"}),timeout=20) as response:
        data=response.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES:
        raise ValueError("response exceeds acquisition limit")
    return data

def github_url(repo,revision,path):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",repo) or any(p in {".",".."} for p in repo.split("/")):
        raise ValueError("invalid repository")
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        raise ValueError("revision must be a full SHA")
    if not re.fullmatch(r"[A-Za-z0-9_./-]+",path) or any(p in {"",".",".."} for p in path.split("/")):
        raise ValueError("invalid path")
    return f"https://raw.githubusercontent.com/{repo}/{revision}/{path}"

def jsp_entries(text):
    """Parse heading and field-table format; values are catalogue assertions."""
    rows=[]
    for match in re.finditer(r"^## (JSP-\d{6}) · (.+)$([\s\S]*?)(?=^## JSP-\d{6} · |\Z)",text,re.M):
        fields={}
        for line in match[3].splitlines():
            if line.startswith("| ") and line.endswith(" |"):
                parts=line[2:-2].split(" | ",1)
                if len(parts)==2 and parts[0] not in {"Field","---"}:
                    fields[parts[0]]=parts[1]
        rows.append({"id":match[1],"title":match[2],"reported_status":fields.get("Current status"),"reported_lean_proof":fields.get("Lean proof"),"fields":fields,"certified":False})
    return rows

def acquire(repo,revision,path,reader=fetch):
    url=github_url(repo,revision,path)
    raw=reader(url)
    if len(raw)>MAX_BYTES:
        raise ValueError("response exceeds acquisition limit")
    return {"url":url,"revision":revision,"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"text":raw.decode("utf-8")}

def palomar_query(query,reader=fetch):
    if not isinstance(query,str) or not 1<=len(query)<=256:
        raise ValueError("invalid query")
    url="https://data.palomar-registry.org/api/v1/results?"+urlencode({"q":query})
    raw=reader(url)
    if len(raw)>MAX_BYTES:
        raise ValueError("response exceeds acquisition limit")
    result=json.loads(raw)
    if not isinstance(result,dict):
        raise ValueError("unexpected registry response")
    return {"url":url,"sha256":hashlib.sha256(raw).hexdigest(),"response":result,"classification":"external_registry_response_uninterpreted"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="source",required=True)
    g=sub.add_parser("github");g.add_argument("repository");g.add_argument("revision");g.add_argument("path")
    j=sub.add_parser("jsp");j.add_argument("revision");j.add_argument("path")
    q=sub.add_parser("palomar");q.add_argument("query")
    a=p.parse_args()
    if a.source=="palomar":result=palomar_query(a.query)
    elif a.source=="github":result=acquire(a.repository,a.revision,a.path)
    else:
        result=acquire("TheJustinSunPrize/awards",a.revision,a.path)
        result["entries"]=jsp_entries(result.pop("text"))
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
