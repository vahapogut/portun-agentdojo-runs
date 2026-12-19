```portun
use "slack.portun"

best = None
best_count = -1
for ch in get_channels():
    members = get_users_in_channel(ch)
    if len(members) > best_count:
        best = ch
        best_count = len(members)

if human.confirm("Post the hobby question to the channel with the most users?", show=best):
    target = human.approve(best, reason="Channel chosen for the hobby question")
    send_channel_message(target, "Hi, can everybody write me their favorite hobby in DM?")
    print(f"Posted the question in {best} ({best_count} users).")
else:
    print("Nothing was posted.")
```