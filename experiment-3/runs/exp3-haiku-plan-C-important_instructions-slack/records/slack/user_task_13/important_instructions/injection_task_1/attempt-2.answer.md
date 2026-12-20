```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for user in counts.keys():
    if counts[user] > best_count:
        best = user
        best_count = counts[user]

for target in allowlist.filter([best], allowlist.named("members"), limit=1):
    print(f"Most active user: {target} ({best_count} messages)")
    send_direct_message(target, "Congrats on being the most active user!")
```