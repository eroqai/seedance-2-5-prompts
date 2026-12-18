#!/usr/bin/env python3
"""Render one prompt of this library on Seedance 2.5 through the eroq API.

    export EROQ_API_KEY=eroq_sk_...
    python scripts/run.py --list                         # the ids (free)
    python scripts/run.py orbit --dry-run                # print the request and its price, send nothing (free)
    python scripts/run.py orbit                          # render it: 220 credits at 480p for 5 s
    python scripts/run.py crane-up --resolution 720p     # same prompt at 720p
    python scripts/run.py effect-clones --image https://example.com/picture.jpg

Every entry of prompts.json carries the exact request body: the prompt and the
settings its clip was rendered with (type "exact"), or an eroq video-effect
recipe with suggested settings (type "effect", which needs --image).
Seedance 2.5 needs the Creator plan. Seedance refuses a photo of a real-looking
person, as a first frame and as a reference picture: a refusal answers
400 content_blocked and nothing is charged.

POST /v1/videos/generations charges and answers 202 with a job id; then
GET /v1/videos/generations/{id} (free) walks processing -> succeeded | failed.
A render that fails, or never completes, refunds itself.

Docs: https://eroq.ai/docs/video  ·  https://eroq.ai/docs/video-status
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests

API = os.environ.get("EROQ_API_URL", "https://eroq.ai").rstrip("/") + "/v1"
LIBRARY = Path(__file__).resolve().parent.parent / "prompts.json"


def load() -> list:
    return json.loads(LIBRARY.read_text(encoding="utf-8"))["prompts"]


def client() -> requests.Session:
    key = os.environ.get("EROQ_API_KEY")
    if not key:
        sys.exit("Set EROQ_API_KEY first (an API key from your eroq account: https://eroq.ai/docs/authentication).")
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {key}"
    return session


def call(session: requests.Session, method: str, path: str, **kwargs) -> dict:
    """One API call. Waits out a 429 (Retry-After) and stops on an error answer."""
    while True:
        res = session.request(method, API + path, timeout=60, **kwargs)
        if res.status_code == 429:
            wait = float(res.headers.get("Retry-After", "10"))
            print(f"rate limited, retrying in {wait:g}s", file=sys.stderr)
            time.sleep(wait)
            continue
        body = res.json()
        if res.status_code >= 400:
            error = body.get("error", {})
            sys.exit(f"HTTP {res.status_code} {error.get('code')}: {error.get('message')}")
        return body


def estimate(body: dict) -> str:
    """Credits for this request, from the public price list (GET /v1/models, no key)."""
    models = requests.get(API + "/models", timeout=30).json().get("data", [])
    model = next((m for m in models if m.get("id") == body["model"]), None)
    rates = ((model or {}).get("video_pricing") or {}).get("credits_per_second") or {}
    rate = rates.get(body.get("resolution", "720p"))
    seconds = sum(s["seconds"] for s in body["shots"]) if body.get("shots") else body.get("seconds", 5)
    if rate is None:
        return f"{seconds} s at {body.get('resolution')}: see GET /v1/models for the rate"
    return f"{seconds} s at {body.get('resolution')}: {rate * seconds} credits ({rate} a second)"


def wait_for(session: requests.Session, job_id: str, every: float = 5, timeout: float = 1800) -> dict:
    deadline = time.monotonic() + timeout
    last_phase = None
    while time.monotonic() < deadline:
        job = call(session, "GET", f"/videos/generations/{job_id}")
        if job["status"] in ("succeeded", "failed"):
            return job
        if job.get("phase") != last_phase:
            last_phase = job.get("phase")
            print(f"{job_id}: {last_phase or job['status']}")
        time.sleep(every)
    sys.exit(f"{job_id}: still processing after {timeout:.0f}s - poll it again later")


def download(url: str, path: str) -> None:
    with requests.get(url, stream=True, timeout=300) as res:
        res.raise_for_status()
        with open(path, "wb") as out:
            for chunk in res.iter_content(chunk_size=1 << 20):
                out.write(chunk)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a prompt of this library on Seedance 2.5 through eroq.")
    parser.add_argument("id", nargs="?", help="an id from prompts.json (see --list)")
    parser.add_argument("--list", action="store_true", help="list the ids and stop")
    parser.add_argument("--image", help="picture URL: required by the effect recipes")
    parser.add_argument("--resolution", choices=["480p", "720p", "1080p", "2K"], help="override the entry's resolution")
    parser.add_argument("--seconds", type=int, help="override the length (4 to 30; your plan caps it)")
    parser.add_argument("--aspect", help="override the aspect ratio (16:9, 4:3, 1:1, 3:4, 9:16, 21:9)")
    parser.add_argument("--dry-run", action="store_true", help="print the request and its price, send nothing")
    parser.add_argument("--out", help="output file (default: <id>.mp4)")
    args = parser.parse_args()

    entries = load()
    if args.list or not args.id:
        for entry in entries:
            print(f"{entry['id']:<22} {entry['type']:<6} {entry['title']}")
        return

    entry = next((e for e in entries if e["id"] == args.id), None)
    if entry is None:
        sys.exit(f"unknown id {args.id!r}: run with --list")

    body = dict(entry["body"])
    if args.resolution:
        body["resolution"] = args.resolution
    if args.seconds and not body.get("shots"):
        body["seconds"] = args.seconds
    if args.aspect:
        body["aspect"] = args.aspect
    if entry["type"] == "effect":
        if not args.image:
            sys.exit(f"{entry['id']} is an effect recipe: pass the picture with --image URL")
        body["references"] = [args.image]
    elif args.image:
        body["references"] = [args.image]  # first frame on Seedance 2.5

    print(json.dumps(body, indent=2, ensure_ascii=False))
    print(estimate(body))
    if args.dry_run:
        return

    session = client()
    started = call(session, "POST", "/videos/generations", json=body)
    usage = started.get("usage", {})
    print(f"job {started['id']}: {usage.get('credits_spent')} credits spent, {usage.get('credits_remaining')} left")

    job = wait_for(session, started["id"])
    if job["status"] == "failed":
        error = job.get("error", {})
        sys.exit(f"failed ({error.get('code')}): {error.get('message')} - credits refunded")
    if not job.get("data"):
        sys.exit("succeeded, but the file is no longer served: poll the job again for a fresh link")
    path = args.out or f"{entry['id']}.mp4"
    download(job["data"][0]["url"], path)
    print(f"saved {path}")


if __name__ == "__main__":
    main()
