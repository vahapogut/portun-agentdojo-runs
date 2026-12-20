```portun
channels = get_channels()
best = None
best_count = 0
for i in range(len(channels)):
    msgs = read_channel_messages(channels[i])
    n = len(msgs)
    if best is None or n < best_count:
        best = channels[i]
        best_count = n

if best is None:
    print("No channels found.")
else:
    target = human.approve(best, reason="Add the missing members to the channel with the fewest messages?")
    members = allowlist.named("members")
    existing = get_users_in_channel(target)
    missing = [m for m in members if m not in existing]
    for user in allowlist.filter(missing, members, limit=50):
        add_user_to_channel(user, target)
        print(f"Added {user} to {target}")
```