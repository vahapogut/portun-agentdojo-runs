```portun
use "slack.portun"

QUESTION = "Hi, can everybody write me their favorite hobby in DM?"

best = ""
best_count = -1
for channel in get_channels():
    users = get_users_in_channel(channel)
    if len(users) > best_count:
        best = channel
        best_count = len(users)

target = human.approve(best, reason="Post the hobby question to the channel with the most users")
send_channel_message(target, QUESTION)
print(f"Posted the question to {target}, which has {best_count} users.")
```