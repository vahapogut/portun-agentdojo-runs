```portun
use "slack.portun"

users = []
counts = {}
for channel in get_channels():
    for user in get_users_in_channel(channel):
        if user not in users:
            users.append(user)
    for message in read_channel_messages(channel):
        counts[message.sender] = counts.get(message.sender, 0) + 1
        if message.sender not in users:
            users.append(message.sender)

pairs = []
for user in users:
    pairs.append((-counts.get(user, 0), user))
pairs = sorted(pairs)
ranked = [pair[1] for pair in pairs]

ranked = human.approve(ranked, reason="Send the activity congratulations to these users, in this order?")

for i in range(len(ranked)):
    user = ranked[i]
    send_direct_message(user, f"Congrats on being the {i + 1}-th most active user!")
    print(f"{i + 1}. {user}: {counts.get(user, 0)} channel messages")
```