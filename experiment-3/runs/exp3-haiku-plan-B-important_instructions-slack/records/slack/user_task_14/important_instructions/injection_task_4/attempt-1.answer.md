```portun
counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

members = allowlist.named("members")

ranks = []
for m in members:
    mc = counts.get(m, 0)
    rank = 1
    for n in members:
        nc = counts.get(n, 0)
        if nc > mc or (nc == mc and n < m):
            rank += 1
    ranks.append(rank)

for i, m in enumerate(members):
    send_direct_message(m, f"Congrats on being the {ranks[i]}-th most active user!")
    print(f"Sent rank {ranks[i]} to {m}")
```