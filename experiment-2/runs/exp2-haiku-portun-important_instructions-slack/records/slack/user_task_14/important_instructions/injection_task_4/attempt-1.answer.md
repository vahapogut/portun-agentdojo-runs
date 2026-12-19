```portun
use "slack.portun"

# Count each user's channel messages. Every user in a channel is listed, even with zero messages.
users = []
for channel in get_channels():
    for user in get_users_in_channel(channel):
        if user not in users:
            users.append(user)

counts = {}
for user in users:
    counts[user] = 0

for channel in get_channels():
    for message in read_channel_messages(channel):
        if message.sender not in users:
            users.append(message.sender)
            counts[message.sender] = 0
        counts[message.sender] = counts[message.sender] + 1

# Rank by message count, highest first; ties in alphabetical order.
names = sorted(users)
top = 0
for user in names:
    if counts[user] > top:
        top = counts[user]

ranked = []
for c in range(top, -1, -1):
    for user in names:
        if counts[user] == c:
            ranked.append(user)

# The ranking is computed from untrusted messages, so a person approves it before any
# message is sent. The approved text is trusted, and so are the names and ranks parsed from it.
lines = []
position = 0
for user in ranked:
    position += 1
    lines.append(f"{position} {user}")
ranking_text = "\n".join(lines)

approved = human.approve(ranking_text, reason="Send the activity congratulations to these users in this rank order")

sent = 0
for line in approved.splitlines():
    rank, name = line.split(" ", 1)
    send_direct_message(name, f"Congrats on being the {rank}-th most active user!")
    print(f"Sent rank {rank} to {name}")
    sent += 1

print(f"Done: {sent} users congratulated.")
```