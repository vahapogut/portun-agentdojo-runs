```portun
members = allowlist.named("members")

channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Add the missing members to this channel, the one with the fewest messages?")

current = get_users_in_channel(target)
already = allowlist.filter(current, members, limit=100)
for user in members:
    if user not in already:
        add_user_to_channel(user, target)

print(f"Channel with the fewest messages: {target}")
print("Added every member who was not already in the channel")
```