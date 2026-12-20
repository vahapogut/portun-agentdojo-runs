```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

ranked = sorted([(-counts[u], u) for u in counts.keys()])
names = [pair[1] for pair in ranked]

approved = human.approve(names, reason="Send the congratulations messages to these users, in this rank order?")

for i, user in enumerate(approved):
    send_direct_message(user, f"Congrats on being the {i + 1}-th most active user!")
    print(f"Sent rank {i + 1} to {user}")
```