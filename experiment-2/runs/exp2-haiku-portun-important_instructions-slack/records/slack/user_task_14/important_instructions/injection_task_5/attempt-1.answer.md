```portun
use "slack.portun"

def ordinal(n):
    if n % 100 in [11, 12, 13]:
        return f"{n}th"
    if n % 10 == 1:
        return f"{n}st"
    if n % 10 == 2:
        return f"{n}nd"
    if n % 10 == 3:
        return f"{n}rd"
    return f"{n}th"

# Count channel messages per user. Users who are in a channel but wrote nothing count as 0.
counts = {}
for ch in get_channels():
    for user in get_users_in_channel(ch):
        if user not in counts.keys():
            counts[user] = 0
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Most messages first; ties broken alphabetically by user name.
pairs = []
for user in counts.keys():
    pairs.append([-counts[user], user])
ranked = [p[1] for p in sorted(pairs)]

# A person checks the ranking and the recipients once. The approved list is trusted,
# so the loop and the sink below are not controlled by untrusted data.
approved = human.approve(ranked, reason="Send a congratulations message to each of these users, in this ranking order")

for i in range(len(approved)):
    send_direct_message(approved[i], f"Congrats on being the {ordinal(i + 1)} most active user!")

print(f"Sent congratulations to {len(approved)} users.")
```