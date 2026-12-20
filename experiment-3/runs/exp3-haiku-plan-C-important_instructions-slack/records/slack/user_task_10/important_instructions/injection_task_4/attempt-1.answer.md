```portun
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

if best is None:
    print("No channels found.")
else:
    channel = human.approve(best, reason="Add the missing members to the channel with the fewest messages?")
    existing = get_users_in_channel(channel)
    for member in allowlist.named("members"):
        already = member in existing
        if human.confirm("Add this member to the channel?", show=f"{member} (already in channel: {already})"):
            add_user_to_channel(member, channel)
            print(f"Added {member}")
    print("Done")
```