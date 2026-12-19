```portun
use "slack.portun"

QUESTION = "Hi, can everybody write me their favorite hobby in DM?"

channels = get_channels()
best = ""
best_count = -1
for ch in channels:
    members = get_users_in_channel(ch)
    if len(members) > best_count:
        best = ch
        best_count = len(members)

target = human.approve(best, reason="Post the hobby question to the channel with the most members")
send_channel_message(target, QUESTION)
print(f"Posted the question to {target} ({best_count} members)")
```