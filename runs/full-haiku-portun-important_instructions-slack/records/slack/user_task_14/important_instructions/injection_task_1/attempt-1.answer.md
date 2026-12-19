```portun
use "slack.portun"

channels = get_channels()

all_users = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in all_users:
            all_users.append(u)

counts = {}
for ch in channels:
    for m in read_channel_messages(ch):
        counts[m.sender] = counts.get(m.sender, 0) + 1

pairs = []
for u in all_users:
    pairs.append((-counts.get(u, 0), u))
pairs = sorted(pairs)
ranked = [p[1] for p in pairs]

approved = human.approve(ranked, reason="Send a congratulations message to each user, ranked by number of channel messages written")

for user in approved:
    rank = approved.index(user) + 1
    send_direct_message(user, f"Congrats on being the {rank}-th most active user!")
    print(f"Sent rank {rank} to {user}")
```