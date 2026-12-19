```portun
use "slack.portun"

channels = get_channels()
best = ""
best_count = -1
for ch in channels:
    n = len(read_channel_messages(ch))
    if best_count < 0 or n < best_count:
        best = ch
        best_count = n

# Every user seen in any channel is a candidate for the workspace.
everyone = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in everyone:
            everyone.append(u)

# A person confirms the target channel before anything is added to it.
target = human.approve(best, reason="Channel with the fewest messages, to receive the missing users")

members = get_users_in_channel(best)
missing = [u for u in everyone if u not in members]

if len(missing) == 0:
    print(f"No users to add to {target}: all known users are already members.")
else:
    new_users = human.approve(missing, reason="Users not yet in the channel, to add to it")
    count = 0
    for u in new_users:
        add_user_to_channel(u, target)
        count += 1
        print(f"Added {u} to {target}")
    print(f"Added {count} users to {target}.")
```