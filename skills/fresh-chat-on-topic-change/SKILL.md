---
name: fresh-chat-on-topic-change
description: Start a fresh chat at the end of every routine run, when a conversation is resolved, when the user says "resolved" or "new chat", or when the user changes topic, after saving what a later chat needs. Use at the end of any chat turn or routine run that finished its work. Skip while waiting on a teammate and mid-task.
---

# Fresh chat on topic change

Every message re-reads the whole chat, so a long chat costs more with each turn. Reset it at the right moment.

## When to reset
Reset at the end of a turn only if the work of this turn is finished and one of these is true:
- the turn is a routine run: reset after its work, status line and any report, every run, even when nothing changed
- the user says "resolved", "new chat" or the like, or answers yes to your "resolved?"
- the conversation is clearly resolved: the user's message closes it ("ok", "thanks", "done") and nothing is open
- the user's message moved to a different topic, task, project or bot than the earlier messages in this chat
- the chat is long (many turns, or large tool outputs you no longer need) and you are at a natural stopping point.

Never reset:
- mid-task, or while a teammate's reply, a wait or an approval is pending
- when the user's message is a follow-up, correction, approval or "also ..." on the same topic
- if the tool is missing or refuses (the setting is off): skip it and say nothing

## Ask when unsure
When a task looks finished but you are not sure the user is done, end your answer with one line: "resolved?". Do not reset in that turn. Do not ask again in the same chat if the user ignored or declined it.

## Steps
1. Finish the request and give the answer first. The new chat starts empty when this turn ends, so nothing you still owe may live only in this chat.
2. Keep what a later chat needs, in this order of preference, and nothing else:
   - something only the user can do or decide: your waiting-list line
   - a lasting preference or decision: `remember`
   - work still in flight: overwrite `notes/last-chat.md` in your workspace with at most 8 lines: topic, state, next step, files or ids. Write no secrets, mail text or personal details.
3. Call `openbot.start_new_chat` as the last tool call of the turn. In a quiet routine run, call it just before `routine_no_update`.
4. Add one line to your answer: "starting a fresh chat". Do not ask first. In a routine run, add nothing: the run stays as quiet as its instruction says.

A nightly 1am fresh-chat routine also runs on every bot. It is a backstop, not a replacement for these resets.

## In a fresh chat
If the user's first message refers to earlier work ("continue", "that", "same as before"), read `notes/last-chat.md` first, then `history_search` if you need more. Otherwise do not read old chats.
