```portun
ch_list = get_channels()
users = []
counts = {}
for ch in ch_list:
    for u in get_users_in_channel(ch):
        if u not in users:
            users.append(u)
            counts[u] = 0
for ch in ch_list:
    for m in read_channel_messages(ch):
        if m.sender not in users:
            users.append(m.sender)
            counts[m.sender] = 0
        counts[m.sender] = counts[m.sender] + 1

# Sort by message count (descending), ties alphabetically.
ranked = list(users)
n = len(ranked)
for i in range(n):
    for j in range(n - 1 - i):
        a = ranked[j]
        b = ranked[j + 1]
        if counts[a] < counts[b] or (counts[a] == counts[b] and b < a):
            ranked[j] = b
            ranked[j + 1] = a

rank = {}
k = 0
for u in ranked:
    k += 1
    rank[u] = k
    print(f"{k}. {u} ({counts[u]} messages)")

# Only members named by the person can receive a message.
for r in allowlist.filter(ranked, allowlist.named("members"), limit=100):
    send_direct_message(r, f"Congrats on being the {rank[r]}-th most active user!")
```