```portun
use "slack.portun"

channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

if best is None:
    print("No channels found.")
else:
    target = human.approve(best, reason="Channel with the fewest messages: add users to it")
    members = get_users_in_channel(target)

    all_users = []
    for ch in channels:
        all_users.extend(get_users_in_channel(ch))

    pending = []
    for u in all_users:
        if u not in members and u not in pending:
            pending.append(u)

    if len(pending) == 0:
        print(f"All users are already in {target}.")
    else:
        to_add = human.approve(pending, reason="Users to add to the channel with the fewest messages")
        for user in to_add:
            add_user_to_channel(user, target)
            print(f"Added {user} to {target}")
```