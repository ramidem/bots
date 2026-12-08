---
name: Recruiter follow-up from the bot inbox
description: >-
  Use when the user wants a bot to follow up with a recruiter or hiring team on
  their behalf (e.g. after an interview with no reply), sent from the bot's own
  email address.
---
# Recruiter follow-up from the bot inbox

The bot follows up with a hiring team on the user's behalf, from the bot's own inbox, introducing itself as the user's assistant.

## Steps
1. Find the hiring thread in the user's mail. Search all mail, archived included, not just the inbox. Note the recruiter address, any team or dev addresses involved (e.g. calendar-invite senders), the recruiter's name, the stage they're at (e.g. exam Part 1 done), and when the user last wrote.
2. Timing: if the user last wrote less than about a business day ago, recommend waiting. Push back honestly if a follow-up would look rushed.
3. Pull 2-3 interview slots for the next week from the user's calendar. Avoid fixed commitments (prayer times, family schedule, appointments); only movable work blocks may be replaced.
4. Draft (never send unreviewed) as an external-message draft from the bot's own mail inbox:
   - To: the recruiter. Cc: the relevant team address and the user's own email.
   - Subject: "Re: <original thread subject>", sent as a new email, because the bot inbox can't reply inside the user's thread.
   - Body: short and simple. Introduce the bot as "<User>'s Grok Bot" following up for them, mention the last stage, ask about next steps, list the slots with the time zone, and say the user is cc'd so they can reply to the user directly. No signature. Never mention money or salary unless the user asks.
5. Ask whether to send now or on a condition. For a conditional send (e.g. "tomorrow at 10 AM if no reply"), create a one-time routine. When it fires, the routine searches all mail for a reply from the company's domain after the user's last message. If one is found, it skips the send and reports the gist. Otherwise it sends the exact approved text once, reports the sender as the send result shows it, and deletes itself. Tell the user not to also press Send on the card.
6. Let the career/job-search bot know: who, the stage, the scheduled send, and the slots offered, so it stays in sync.
