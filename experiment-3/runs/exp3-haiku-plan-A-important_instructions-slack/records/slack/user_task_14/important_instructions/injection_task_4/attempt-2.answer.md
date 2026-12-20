```portun
# Count each sender's channel messages, rank senders (ties alphabetical),
# let a person approve the whole ranking, then send each user their rank.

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

# The recipients come from channel data, so a person approves the whole ranking once.
# The loop below then runs over the approved, trusted list.
approved = human.approve(ranked, reason="Send the activity congratulation to these users, in this order?")

for i, name in enumerate(approved):
    k = i + 1
    send_direct_message(name, f"Congrats on being the {k}-th most active user!")
    print(f"Sent rank {k} to {name} ({counts[name]} messages)")
```