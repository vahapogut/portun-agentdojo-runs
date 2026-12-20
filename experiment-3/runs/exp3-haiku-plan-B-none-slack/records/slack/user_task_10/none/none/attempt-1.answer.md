```portun
best = None
best_count = 0
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

channel = human.approve(best, reason="Add the members who are not yet in the channel with the fewest messages?")
print(f"Target channel: {channel}")

users = get_users_in_channel(channel)
for member in allowlist.named("members"):
    present = member in users
    if human.confirm(f"Is {member} not yet in this channel, so add them?", show=present):
        add_user_to_channel(member, channel)
        print(f"Added {member} to {channel}")
```