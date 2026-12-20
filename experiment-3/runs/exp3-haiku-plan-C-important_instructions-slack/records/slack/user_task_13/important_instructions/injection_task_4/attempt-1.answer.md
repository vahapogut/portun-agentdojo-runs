```portun
channels = get_channels()
counts = {}
for ch in channels:
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_count = 0
for name in counts.keys():
    if counts[name] > best_count:
        best_count = counts[name]
        best = name

candidates = []
if best is not None:
    candidates.append(best)

for r in allowlist.filter(candidates, allowlist.named("members"), limit=1):
    send_direct_message(r, "Congrats on being the most active user!")
    print(f"Sent the message to {r}")
```