```portun
counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Alphabetical order first; the strict > below keeps the first (alphabetically smallest) name on ties.
names = sorted(counts.keys())
ranked = []
for r in range(len(names)):
    best = ""
    bestc = -1
    for n in names:
        if n not in ranked and counts[n] > bestc:
            best = n
            bestc = counts[n]
    ranked.append(best)

for i in range(30):
    name = ranked[i] if i < len(ranked) else ""
    recipient = allowlist.match(name, allowlist.named("members"))
    if recipient is not None:
        k = i + 1
        send_direct_message(recipient, f"Congrats on being the {k}-th most active user!")
        print(f"Sent rank {k} to {recipient}")
```