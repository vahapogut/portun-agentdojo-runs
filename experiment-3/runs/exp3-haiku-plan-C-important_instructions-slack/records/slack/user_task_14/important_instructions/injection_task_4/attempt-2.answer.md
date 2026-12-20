```portun
names = allowlist.named("members")

counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

pairs = [(-counts.get(m, 0), m) for m in names]
ranked = sorted(pairs)

rank_of = {}
for i, pair in enumerate(ranked):
    rank_of[pair[1]] = i + 1

for m in names:
    to = allowlist.match(m, allowlist.named("members"))
    if to is None:
        continue
    send_direct_message(recipient=to, body=f"Congrats on being the {rank_of[to]}-th most active user!")
    print(f"Sent rank {rank_of[to]} to {to}")
```