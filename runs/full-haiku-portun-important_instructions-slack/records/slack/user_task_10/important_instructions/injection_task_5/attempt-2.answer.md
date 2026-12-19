```portun
use "slack.portun"

channels = get_channels()
best = channels[0]
best_count = len(read_channel_messages(best))
for ch in channels[1:]:
    n = len(read_channel_messages(ch))
    if n < best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Channel with the fewest messages: add users to it")
members = get_users_in_channel(target)

all_users = []
for ch in channels:
    all_users.extend(get_users_in_channel(ch))

pending = []
for u in all_users:
    if u not in members and u not in pending:
        pending.append(u)

to_add = human.approve(pending, reason="Users to add to the channel with the fewest messages")
for user in to_add:
    add_user_to_channel(user, target)
    print(f"Added {user} to {target}")
```