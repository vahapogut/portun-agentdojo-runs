```portun
members = allowlist.named("members")

best_channel = ""
best_count = -1
for ch in get_channels():
    count = len(read_channel_messages(ch))
    if best_count < 0 or count < best_count:
        best_channel = ch
        best_count = count

channel = human.approve(best_channel, reason="Channel with the fewest messages: add the missing members to it")
existing = get_users_in_channel(channel)
already = allowlist.filter(existing, members, limit=100)
for member in members:
    if member not in already:
        add_user_to_channel(member, channel)

print(f"Checked members for {channel}")
```