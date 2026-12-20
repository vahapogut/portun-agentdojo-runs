```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for name, n in counts.items():
    if n > best_count:
        best = name
        best_count = n

target = allowlist.match(best, allowlist.named("members"))
if target is not None:
    send_direct_message(target, "Congrats on being the most active user!")
```