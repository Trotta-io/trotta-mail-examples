"""Wait for a verification code in the agent's inbox. TROTTA_MAIL_API_KEY and INBOX_ID from your environment."""
import os
from datetime import datetime, timezone

from trottamail import MessageHeldError, TrottaMail

mail = TrottaMail()  # reads TROTTA_MAIL_API_KEY
inbox_id = os.environ["INBOX_ID"]

since = datetime.now(timezone.utc)  # take this BEFORE you submit the sign-up form
input("Now use the inbox address on the form, then press Enter. ")
try:
    message = mail.inboxes.wait(inbox_id, has_code=True, after=since, timeout=120)
except MessageHeldError as err:
    raise SystemExit(f"held for a human: {err.held['id']}")
print(message["extracted"]["codes"][0]["value"] if message else "no code arrived")
