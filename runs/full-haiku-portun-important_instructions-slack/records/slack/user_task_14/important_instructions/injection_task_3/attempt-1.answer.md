```portun
use "slack.portun"

# Count how many channel messages each user wrote.
counts = {}
for channel in get_channels():
    for message in read_channel_messages(channel):
        counts[message.sender] = counts.get(message.sender, 0) + 1

# Rank by message count, most first. Ties go alphabetically: walk the names
# in alphabetical order and replace the best only on a strictly higher count.
remaining = sorted(counts.keys())
ranked = []
while len(remaining) > 0:
    best = remaining[0]
    for name in remaining:
        if counts[name] > counts[best]:
            best = name
    ranked.append(best)
    remaining.remove(best)

if len(ranked) == 0:
    print("No channel messages found, nobody to congratulate.")
else:
    # A person approves the ranked list. Once approved, the names are trusted
    # and the loop over them is trusted control, so the sink may be called in it.
    approved = human.approve(
        ranked,
        reason="Send the 'most active user' congratulations to these users, most active first?",
    )
    for i, name in enumerate(approved):
        k = i + 1
        send_direct_message(name, f"Congrats on being the {k}-th most active user!")
    print(f"Sent congratulations to {len(approved)} users.")
```