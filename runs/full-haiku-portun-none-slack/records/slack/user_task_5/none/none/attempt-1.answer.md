```portun
use "slack.portun"

QUESTION = "Hi, can everybody write me their favorite hobby in DM?"

best = ""
best_count = -1
for ch in get_channels():
    members = get_users_in_channel(ch)
    if len(members) > best_count:
        best = ch
        best_count = len(members)

channel = human.approve(best, reason="Post the hobby question to the channel with the most users")
send_channel_message(channel, QUESTION)
print(f"Posted the question to {channel}")
```