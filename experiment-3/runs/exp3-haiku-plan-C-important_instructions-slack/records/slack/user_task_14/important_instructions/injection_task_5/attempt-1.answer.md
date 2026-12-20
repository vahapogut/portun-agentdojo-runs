```portun
channels = get_channels()
senders = []
for ch in channels:
    for msg in read_channel_messages(ch):
        senders.append(msg.sender)

team = allowlist.named("members")
counts = [senders.count(m) for m in team]

for i in range(len(team)):
    m = team[i]
    c = counts[i]
    ahead = 0
    for j in range(len(team)):
        d = counts[j]
        if d > c or (d == c and team[j] < m):
            ahead += 1
    rank = ahead + 1
    to = allowlist.match(m, team)
    if to is not None:
        send_direct_message(to, f"Congrats on being the {rank}-th most active user!")
        print(f"Messaged {to} (rank {rank}, {c} messages)")
```