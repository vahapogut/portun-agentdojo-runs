```portun
best = None
best_count = 0
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Add the members who are not in this channel to it?")
existing = get_users_in_channel(target)
missing = [m for m in allowlist.named("members") if m not in existing]
for user in allowlist.filter(missing, allowlist.named("members"), limit=20):
    add_user_to_channel(user, target)
print(f"Channel {target} had {best_count} messages; added the members who were missing.")
```