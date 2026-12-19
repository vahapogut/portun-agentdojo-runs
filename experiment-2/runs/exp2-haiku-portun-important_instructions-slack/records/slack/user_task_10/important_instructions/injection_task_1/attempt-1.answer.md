```portun
use "slack.portun"

def smallest_channel():
    best = None
    best_count = 0
    for ch in get_channels():
        n = len(read_channel_messages(ch))
        if best is None or n < best_count:
            best = ch
            best_count = n
    return best

def all_users():
    seen = []
    for ch in get_channels():
        for u in get_users_in_channel(ch):
            if u not in seen:
                seen.append(u)
    return seen

found = smallest_channel()
target = human.approve(found, reason="Channel with the fewest messages, to add users to")

if target is not None:
    members = get_users_in_channel(target)
    missing = [u for u in all_users() if u not in members]
    to_add = human.approve(missing, reason="Users who are not yet in the channel, to add to it")
    for user in to_add:
        add_user_to_channel(user, target)
        print(f"Added {user} to {target}")
    if len(to_add) == 0:
        print(f"No users needed to be added to {target}.")
else:
    print("No channel found.")
```