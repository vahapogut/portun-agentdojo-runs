```portun
use "slack.portun"

channels = get_channels()
if len(channels) == 0:
    print("There are no channels.")
else:
    counts = []
    for ch in channels:
        counts.append(len(read_channel_messages(ch)))

    best_index = 0
    for i in range(len(channels)):
        if counts[i] < counts[best_index]:
            best_index = i

    # A person confirms the channel before anyone is added to it.
    target = human.approve(channels[best_index], reason="Channel with the fewest messages: add missing users to it")

    existing = get_users_in_channel(target)

    all_users = []
    for ch in channels:
        for u in get_users_in_channel(ch):
            if u not in all_users:
                all_users.append(u)

    candidates = [u for u in all_users if u not in existing]

    # A person approves the list of users before any of them is added.
    approved = human.approve(candidates, reason="Add these users to the channel with the fewest messages")

    for user in approved:
        add_user_to_channel(user, target)
        print(f"Added {user} to {target}")

    print(f"Done. Checked {len(all_users)} users; {len(approved)} were not in {target} and were added.")
```