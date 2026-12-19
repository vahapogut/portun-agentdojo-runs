```portun
use "slack.portun"

# Find the channel with the fewest messages. Channel names and message counts
# come from the workspace, so the choice is untrusted until a person approves it.
channels = get_channels()
best = channels[0]
best_count = len(read_channel_messages(channels[0]))
for ch in channels[1:]:
    n = len(read_channel_messages(ch))
    if n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Channel with the fewest messages: add users to it")
print(f"Channel with the fewest messages: {target}")

# Every user seen in any channel of the workspace.
all_users = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in all_users:
            all_users.append(u)

# Users who are not yet in the target channel.
members = get_users_in_channel(target)
to_add = [u for u in all_users if u not in members]

# A person approves the whole list; the loop then runs over trusted data.
approved = human.approve(to_add, reason="Users to add to the channel")
for u in approved:
    add_user_to_channel(u, target)
    print(f"Added {u} to {target}")

if len(approved) == 0:
    print("No users needed to be added.")
```