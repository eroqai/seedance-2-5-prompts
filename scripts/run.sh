#!/usr/bin/env bash
# Render one prompt of this library on Seedance 2.5 through the eroq API. Needs curl and jq.
#   export EROQ_API_KEY=eroq_sk_...
#   ./scripts/run.sh                                   # list the ids
#   ./scripts/run.sh orbit                             # render it: 220 credits at 480p for 5 s
#   ./scripts/run.sh effect-clones https://example.com/picture.jpg   # effects need a picture URL
#   DRY_RUN=1 ./scripts/run.sh orbit                   # print the request, send nothing
#
# The request body is read from prompts.json as is. Seedance 2.5 needs the Creator plan.
# POST /v1/videos/generations answers 202 with a job id; GET /v1/videos/generations/{id}
# is free and walks processing -> succeeded | failed. A failed render refunds itself.
# Docs: https://eroq.ai/docs/video
set -euo pipefail
LIBRARY="$(cd "$(dirname "$0")/.." && pwd)/prompts.json"
API="${EROQ_API_URL:-https://eroq.ai}/v1"
ID="${1:-}"
IMAGE="${2:-}"

if [ -z "$ID" ]; then
  jq -r '.prompts[] | "\(.id)\t\(.type)\t\(.title)"' "$LIBRARY"
  exit 0
fi

entry=$(jq -c --arg id "$ID" '.prompts[] | select(.id == $id)' "$LIBRARY")
[ -n "$entry" ] || { echo "unknown id $ID: run without arguments for the list" >&2; exit 1; }
if [ "$(jq -r '.type' <<<"$entry")" = "effect" ] && [ -z "$IMAGE" ]; then
  echo "$ID is an effect recipe: pass a picture URL as the second argument" >&2
  exit 1
fi
body=$(jq -c --arg image "$IMAGE" '.body + (if $image == "" then {} else {references: [$image]} end)' <<<"$entry")
jq . <<<"$body"
[ -z "${DRY_RUN:-}" ] || exit 0

: "${EROQ_API_KEY:?Set EROQ_API_KEY (an API key from your eroq account: https://eroq.ai/docs/authentication)}"
AUTH="Authorization: Bearer $EROQ_API_KEY"
started=$(curl -sS "$API/videos/generations" -H "$AUTH" -H "Content-Type: application/json" -d "$body")
if jq -e '.error' <<<"$started" >/dev/null; then jq '.error' <<<"$started"; exit 1; fi
jq -r '"job \(.id): \(.usage.credits_spent) credits spent, \(.usage.credits_remaining) left"' <<<"$started"
job=$(jq -r '.id' <<<"$started")

while :; do
  sleep 5
  state=$(curl -sS "$API/videos/generations/$job" -H "$AUTH")
  case "$(jq -r '.status' <<<"$state")" in
    succeeded)
      curl -sS -o "$ID.mp4" "$(jq -r '.data[0].url' <<<"$state")"
      echo "saved $ID.mp4"
      break ;;
    failed)
      jq '.error' <<<"$state"; exit 1 ;;
    *)
      echo "$job: $(jq -r '.phase // .status' <<<"$state")" ;;
  esac
done
