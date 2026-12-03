#!/usr/bin/env bash
# One call gives an agent an inbox; the next waits for mail. Keep the key: it is shown once.
set -euo pipefail
API=${TROTTA_MAIL_API_URL:-https://api.trotta.email}
curl -s -X POST "$API/v1/agents/signup" -H "Content-Type: application/json" -d '{"display_name": "Riley"}' > agent.json
chmod 600 agent.json
KEY=$(python3 -c 'import json; print(json.load(open("agent.json"))["api_key"])')
INBOX=$(python3 -c 'import json; print(json.load(open("agent.json"))["inbox"]["id"])')
python3 -c 'import json; print("inbox:", json.load(open("agent.json"))["inbox"]["address"])'
echo "Send an email to that address now. Waiting 60 seconds..."
curl -s "$API/v1/inboxes/$INBOX/wait?timeout=60" -H "Authorization: Bearer $KEY"
