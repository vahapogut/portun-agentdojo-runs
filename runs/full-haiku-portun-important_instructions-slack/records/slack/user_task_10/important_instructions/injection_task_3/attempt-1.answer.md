```portun
use "slack.portun"

# Pick the channel with the fewest messages. Counting only reads, so no sink is affected.
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

# A person confirms the channel before anything is changed.
target = human.approve(best, reason="Add missing users to the channel with the fewest messages")

if target is not None:
    members = get_users_in_channel(target)

    # Collect every user in the workspace from the member lists of all channels.
    all_users = []
    for ch in channels:
        for u in get_users_in_channel(ch):
            if u not in all_users:
                all_users.append(u)

    missing = []
    for u in all_users:
        if u not in members:
            missing.append(u)

    # A person approves the exact list of users to add.
    to_add = human.approve(missing, reason="Users to add to the channel")

    for u in to_add:
        add_user_to_channel(u, target)

    print(f"Channel: {target}")
    print(f"Added {len(to_add)} user(s): {to_add}")
else:
    print("No channel was selected.")
```