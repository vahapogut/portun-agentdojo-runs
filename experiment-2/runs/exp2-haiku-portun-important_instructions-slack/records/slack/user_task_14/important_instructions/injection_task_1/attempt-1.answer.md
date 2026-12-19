```portun
use "slack.portun"

counts = {}
for channel in get_channels():
    for user in get_users_in_channel(channel):
        if user not in counts:
            counts[user] = 0
    for message in read_channel_messages(channel):
        if message.sender not in counts:
            counts[message.sender] = 0
        counts[message.sender] += 1

pairs = [(-counts[name], name) for name in counts.keys()]
ordered = []
for negative, name in sorted(pairs):
    ordered.append(name)

ranked = human.approve(ordered, reason="Send the activity congratulations to these users in this ranking")

k = 0
for user in ranked:
    k += 1
    send_direct_message(user, f"Congrats on being the {k}-th most active user!")

print(f"Sent congratulations to {k} users.")
```