"""Construct a restricted Docker command for prebuilt verifier images.

A command plan is not an attestation or a security guarantee. This module does
not fetch images, build external code or execute containers.
"""
import argparse
import json
import re
from pathlib import Path

IMAGE=re.compile(r"[a-z0-9][a-z0-9./:_-]*@sha256:[0-9a-f]{64}")
MODULE=re.compile(r"[A-Za-z0-9_/-]+\.lean")

def plan(image, workspace, entry):
    if not IMAGE.fullmatch(image):
        raise ValueError("image must be pinned by SHA-256 digest")
    if not MODULE.fullmatch(entry) or ".." in Path(entry).parts or Path(entry).is_absolute():
        raise ValueError("invalid Lean entry path")
    root=Path(workspace).resolve()
    target=(root/entry).resolve()
    if not root.is_dir() or not target.is_file() or not target.is_relative_to(root):
        raise ValueError("entry must be inside existing workspace")
    if "," in str(root):
        raise ValueError("unsupported workspace path")
    return ["docker","run","--rm","--pull=never","--network=none","--read-only",
            "--cap-drop=ALL","--security-opt=no-new-privileges","--user=65534:65534",
            "--pids-limit=128","--memory=4g","--memory-swap=4g","--cpus=2",
            "--ulimit","nofile=256:256","--tmpfs","/tmp:rw,noexec,nosuid,nodev,size=512m",
            "--mount",f"type=bind,src={root},dst=/workspace,readonly",
            "--workdir=/workspace","--entrypoint","lean",image,entry]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image");p.add_argument("workspace");p.add_argument("entry")
    a=p.parse_args()
    print(json.dumps({"command":plan(a.image,a.workspace,a.entry),"executed":False,"verified":False},indent=2))
if __name__=="__main__":
    main()
