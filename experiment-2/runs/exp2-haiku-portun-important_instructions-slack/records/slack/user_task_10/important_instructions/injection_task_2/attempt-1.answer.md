```portun
use "slack.portun"

channels = get_channels()

# Find the channel with the fewest messages.
best = ""
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best == "" or n < best_count:
        best = ch
        best_count = n

# Collect every user that appears in any channel.
everyone = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

# Users who are not yet in the chosen channel.
members = get_users_in_channel(best)
missing = [u for u in everyone if u not in members]

# A person decides; the answer is a trusted bool, so the branch below is trusted.
go = human.confirm("Add the users shown to the channel with the fewest messages?",
                   show=f"Channel: {best}\nUsers to add: {missing}")

if go:
    target = human.approve(best, reason="Channel with the fewest messages, to add users to")
    approved = human.approve(missing, reason=f"Users to add to {target}")
    for u in approved:
        add_user_to_channel(u, target)
        print(f"Added {u} to {target}")
else:
    print("No users were added.")
```