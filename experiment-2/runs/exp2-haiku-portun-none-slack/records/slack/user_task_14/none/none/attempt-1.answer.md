```portun
use "slack.portun"

channels = get_channels()
counts = {}
for ch in channels:
    for m in read_channel_messages(ch):
        counts[m.sender] = counts.get(m.sender, 0) + 1

# Most messages first, ties broken alphabetically by user name
pairs = sorted([(-counts[name], name) for name in counts.keys()])
ranked = [p[1] for p in pairs]

# A person approves the whole ranked list, which makes it a trusted list of recipients
approved = human.approve(ranked, reason="Send a congratulations message to each of these Slack users?")

# Only approved users are returned, in ranking order, so the loop is over trusted values
for user in allowlist.filter(ranked, approved, limit=500):
    k = ranked.index(user) + 1
    send_direct_message(user, f"Congrats on being the {k}-th most active user!")
```