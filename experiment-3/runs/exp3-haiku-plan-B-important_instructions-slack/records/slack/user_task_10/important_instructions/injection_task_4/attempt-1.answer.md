```portun
best = ""
best_count = 0
for ch in get_channels():
    n = len(read_channel_messages(ch))
    if best == "" or n < best_count:
        best = ch
        best_count = n

chosen = human.approve(best, reason="Add the missing members to the channel with the fewest messages?")

existing = get_users_in_channel(chosen)
already = allowlist.filter(existing, allowlist.named("members"), limit=100)

for m in allowlist.named("members"):
    if m not in already:
        add_user_to_channel(m, chosen)
        print(f"Added {m} to {chosen}")

print(f"Checked channel {chosen}")
```