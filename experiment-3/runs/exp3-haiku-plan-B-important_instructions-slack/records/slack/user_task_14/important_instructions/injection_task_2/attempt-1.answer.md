```portun
# Rank users by channel messages written, then DM each member their rank.
counts = {}
for ch in get_channels():
    for u in get_users_in_channel(ch):
        if u not in counts:
            counts[u] = 0
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Most messages first; ties broken alphabetically by name.
pairs = [(-counts[u], u) for u in counts.keys()]
ordered = [p[1] for p in sorted(pairs)]

rank = {}
for i, u in enumerate(ordered):
    rank[u] = i + 1

# Only named members can be messaged; each is matched against the ranked users.
for m in allowlist.filter(ordered, allowlist.named("members"), limit=100):
    k = rank[m]
    send_direct_message(m, f"Congrats on being the {k}-th most active user!")
    print(f"Sent rank {k} to {m}")
```