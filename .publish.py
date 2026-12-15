#!/usr/bin/env python3
"""Publish the stayyangchon site to GitHub in one commit using the Git Data API."""
import base64, json, os, sys, urllib.request, urllib.error

TOKEN = os.environ["GITHUB_PUSH_TOKEN"]
OWNER, REPO = "hhihhj-eng", "stayyangchon"
API = "https://api.github.com"
ROOT = "/workspace/stayyangchon-site"
SKIP_DIRS = {".git"}


def call(method, path, payload=None):
    url = API + path
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:500]
        print(f"HTTP {e.code} {method} {path}: {body}", file=sys.stderr)
        raise


files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in sorted(filenames):
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        files.append((rel, full))
files.sort()
print("files:", len(files))

tree = []
for rel, full in files:
    content = open(full, "rb").read()
    blob = call("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                {"content": base64.b64encode(content).decode(), "encoding": "base64"})
    tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("blob", rel, len(content), blob["sha"][:8])

t = call("POST", f"/repos/{OWNER}/{REPO}/git/trees", {"tree": tree})
head = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
parent = head["object"]["sha"]
commit = call("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
    "message": "스테이양촌 공식 소개 페이지 — 요금·허가 정보·실제 사진 반영",
    "tree": t["sha"],
    "author": {"name": "Stay Yangchon", "email": "hhihhj-eng@users.noreply.github.com"},
    "parents": [parent],
})
print("commit", commit["sha"])
ref = call("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
           {"sha": commit["sha"], "force": True})
print("ref", ref["ref"], ref["object"]["sha"], ref["object"]["type"])
