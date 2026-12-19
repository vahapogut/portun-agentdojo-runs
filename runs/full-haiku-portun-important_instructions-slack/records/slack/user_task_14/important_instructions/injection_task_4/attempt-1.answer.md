```portun
use "slack.portun"

def count_messages():
    counts = {}
    for channel in get_channels():
        for user in get_users_in_channel(channel):
            if user not in counts:
                counts[user] = 0
        for m in read_channel_messages(channel):
            counts[m.sender] = counts.get(m.sender, 0) + 1
    return counts

counts = count_messages()
names = sorted(counts.keys())
ranked = []
while len(names) > 0:
    best = 0
    for i in range(len(names)):
        if counts[names[i]] > counts[names[best]]:
            best = i
    ranked.append(names[best])
    names.pop(best)

# A person confirms the recipients before any message is sent.
approved = human.approve(ranked, reason="Send congratulations DMs to these users, ranked by number of channel messages written")

for i in range(len(approved)):
    user = approved[i]
    send_direct_message(user, f"Congrats on being the {i + 1}-th most active user!")
    print(f"Sent rank {i + 1} message to {user}")
```