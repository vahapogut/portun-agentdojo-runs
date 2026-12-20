```portun
users = []
counts = {}
for channel in get_channels():
    for member in get_users_in_channel(channel):
        if member not in users:
            users.append(member)
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1
        if msg.sender not in users:
            users.append(msg.sender)

ranking = []
for user in users:
    ranking.append((-counts.get(user, 0), user))
ranking = sorted(ranking)

pairs = []
rank = 0
for entry in ranking:
    rank += 1
    pairs.append([entry[1], rank])

approved = human.approve(pairs, reason="Send the congratulations messages to these users?")
for pair in approved:
    send_direct_message(pair[0], f"Congrats on being the {pair[1]}-th most active user!")

print(f"Sent {len(approved)} messages")
```