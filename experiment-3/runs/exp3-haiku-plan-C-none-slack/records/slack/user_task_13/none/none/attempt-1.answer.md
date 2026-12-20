```portun
counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_count = 0
for name in counts.keys():
    if counts[name] > best_count:
        best = name
        best_count = counts[name]

target = allowlist.match(best, allowlist.named("members"))
if target is not None:
    send_direct_message(target, "Congrats on being the most active user!")
    print(f"Sent the congratulations to {target}")
else:
    print("The most active user is not on the member list; no message sent.")
```