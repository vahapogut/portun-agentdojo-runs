```portun
members = allowlist.named("members")

counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

for m in members:
    mc = counts.get(m, 0)
    rank = 1
    for n in members:
        nc = counts.get(n, 0)
        if nc > mc or (nc == mc and n < m):
            rank += 1
    to = allowlist.match(m, allowlist.named("members"))
    if to is not None:
        send_direct_message(to, f"Congrats on being the {rank}-th most active user!")
        print(f"Sent rank {rank} to {to}")
```