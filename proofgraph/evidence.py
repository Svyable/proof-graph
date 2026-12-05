"""Content-addressed evidence envelopes; integrity is not mathematical validity."""
import hashlib
import json
from pathlib import Path

def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def envelope(files, metadata):
    if metadata.get("status") not in {"candidate","pending_replay","conditional_unverified","unresolved"}:
        raise ValueError("external verification backend required for certified status")
    artifacts={}
    for name,path in sorted(files.items()):
        artifacts[name]=hashlib.sha256(Path(path).read_bytes()).hexdigest()
    payload={"schema_version":"0.1","metadata":metadata,"artifacts":artifacts}
    return {"payload":payload,"sha256":digest(payload),"certified":False}

def intact(record):
    return record.get("certified") is False and record.get("sha256")==digest(record["payload"])
