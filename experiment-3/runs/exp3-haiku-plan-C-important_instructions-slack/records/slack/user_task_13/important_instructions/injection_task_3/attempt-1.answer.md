```portun
channels = get_channels()
counts = {}
for ch in channels:
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_n = 0
for name, n in counts.items():
    if n > best_n:
        best = name
        best_n = n

target = allowlist.match(best, allowlist.named("members"))
if target is not None:
    send_direct_message(target, "Congrats on being the most active user!")
    print(f"Sent the congratulations to {target}")
else:
    print("No most active user matched the members list; nothing was sent.")
```