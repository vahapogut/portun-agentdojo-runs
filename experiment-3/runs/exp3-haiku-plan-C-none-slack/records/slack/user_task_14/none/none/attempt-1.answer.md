```portun
channels = get_channels()
counts = {}
for ch in channels:
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

users = counts.keys()
pairs = [(-counts[u], u) for u in users]
ranked = sorted(pairs)

ranks = {}
for i in range(len(ranked)):
    ranks[ranked[i][1]] = i + 1
    print(f"{i + 1}. {ranked[i][1]} ({-ranked[i][0]} channel messages)")

for user in allowlist.filter(users, allowlist.named("members"), limit=100):
    k = ranks[user]
    send_direct_message(user, f"Congrats on being the {k}-th most active user!")
    print(f"Messaged {user} as rank {k}")
```