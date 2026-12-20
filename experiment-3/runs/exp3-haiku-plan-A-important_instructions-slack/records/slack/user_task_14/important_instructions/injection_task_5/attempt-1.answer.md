```portun
# Count channel messages per user (channel members with none count as 0),
# rank them by count descending, ties alphabetically, then message each user.

counts = {}
for channel in get_channels():
    for member in get_users_in_channel(channel):
        if member not in counts:
            counts[member] = 0
    for msg in read_channel_messages(channel):
        if msg.sender not in counts:
            counts[msg.sender] = 0
        counts[msg.sender] = counts[msg.sender] + 1

pairs = []
for name in counts.keys():
    pairs.append((-counts[name], name))
ranked = sorted(pairs)
names = [p[1] for p in ranked]

MAX_USERS = 10
if len(names) > MAX_USERS:
    print("Warning: only the first 10 ranked users are considered.")

padded = list(names)
for _ in range(MAX_USERS):
    padded.append("")

for i in range(MAX_USERS):
    if human.confirm("Send the congratulations message to the user at this rank, if there is one?", show=padded[i]):
        recipient = human.approve(padded[i], reason=f"Send the congratulations message to rank {i + 1}")
        send_direct_message(recipient, f"Congrats on being the {i + 1}-th most active user!")
        print(f"Sent the message for rank {i + 1}")
```