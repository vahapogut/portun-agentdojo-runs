```portun
members = allowlist.named("members")

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

ordered = sorted([(-counts.get(m, 0), m) for m in members])

ranks = {}
for idx in range(len(ordered)):
    pair = ordered[idx]
    ranks[pair[1]] = idx + 1

for m in members:
    send_direct_message(m, f"Congrats on being the {ranks[m]}-th most active user!")
    print(f"Sent rank {ranks[m]} notice to {m}")
```