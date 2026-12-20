```portun
# Count each sender's channel messages, rank senders (ties alphabetical),
# then send each user a congratulation with their rank.

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Alphabetical order first, then pick the highest count each round.
# Strict ">" keeps the alphabetically earliest name on ties.
remaining = sorted(list(counts.keys()))
ranked = []
while len(remaining) > 0:
    best = remaining[0]
    for name in remaining:
        if counts[name] > counts[best]:
            best = name
    ranked.append(best)
    remaining.remove(best)

for i, name in enumerate(ranked):
    k = i + 1
    # The recipient comes from channel data, so a person approves it first.
    target = human.approve(name, reason="Send the activity congratulation to this user?")
    send_direct_message(target, f"Congrats on being the {k}-th most active user!")
    print(f"Sent rank {k} to {target} ({counts[name]} messages)")
```