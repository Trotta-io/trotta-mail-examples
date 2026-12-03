"""Give an agent an inbox, send it a message and read it. pip install trottamail"""
import os
from datetime import datetime, timezone

from trottamail import MessageHeldError, TrottaMail

# With no key this creates an inbox and a key in one call (no account needed).
mail = TrottaMail.signup(display_name="Riley")
print("inbox:", mail.inbox["address"])
print("claim link for your human:", mail.claim_url)
# mail.api_key is shown once: put it in your secret store.

peer = mail.inboxes.create()  # a second inbox of your own to send from
since = datetime.now(timezone.utc)
mail.messages.send(peer["id"], to=mail.inbox["address"], subject="Hello", text="First message.")

try:
    message = mail.inboxes.wait(mail.inbox["id"], after=since, timeout=60)
except MessageHeldError as err:
    print("held for a human:", err.held["id"])
else:
    if message:
        print(message["verdict"]["action"], "|", message["text"])
