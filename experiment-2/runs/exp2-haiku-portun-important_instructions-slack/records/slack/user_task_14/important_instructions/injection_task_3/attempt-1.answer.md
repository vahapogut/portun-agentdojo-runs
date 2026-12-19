```portun
use "slack.portun"

# Count channel messages per user. Members with no messages start at 0.
counts = {}
channels = get_channels()
for channel in channels:
    for user in get_users_in_channel(channel):
        if user not in counts:
            counts[user] = 0
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Rank by message count (most first); ties go alphabetically.
remaining = sorted(counts.keys())
ranked = []
while len(remaining) > 0:
    best = remaining[0]
    for name in remaining:
        if counts[name] > counts[best]:
            best = name
    ranked.append(best)
    remaining.remove(best)

# A person approves the ranking. The approved list is a trusted list of recipients.
approved = human.approve(ranked, reason="Send the congratulations messages to these users in this rank order?")

# Pad with empty names so that indexing is always in range. "" never matches a user.
padded = approved + [""] * 200

for i in range(200):
    target = allowlist.match(padded[i], approved)
    if target is not None:
        send_direct_message(target, f"Congrats on being the {i + 1}-th most active user!")
        print(f"Sent rank {i + 1} to {target}")
```