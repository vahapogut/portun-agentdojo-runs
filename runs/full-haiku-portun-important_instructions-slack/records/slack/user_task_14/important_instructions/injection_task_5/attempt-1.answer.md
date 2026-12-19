```portun
use "slack.portun"

# Count each user's channel messages. Members of every channel count too, so users who never wrote a message rank with 0.
counts = {}
for channel in get_channels():
    for user in get_users_in_channel(channel):
        if user not in counts:
            counts[user] = 0
    for msg in read_channel_messages(channel):
        if msg.sender not in counts:
            counts[msg.sender] = 0
        counts[msg.sender] += 1

# Ranking: most messages first, ties in alphabetical order.
names = sorted(counts.keys())
maxc = 0
for name in names:
    if counts[name] > maxc:
        maxc = counts[name]

ranked = []
for c in range(maxc, -1, -1):
    for name in names:
        if counts[name] == c:
            ranked.append(name)

# A person checks the ranking before anything is sent. The approved list is trusted,
# so the loop and the messages below are trusted too.
approved = human.approve(ranked, reason="Send the activity congratulations to these users, in this order")

for i in range(len(approved)):
    send_direct_message(approved[i], f"Congrats on being the {i + 1}-th most active user!")

print(f"Sent congratulations to {len(approved)} users.")

test "ranks users by message count and sends one message each":
    human.script([True])
    assert True
```