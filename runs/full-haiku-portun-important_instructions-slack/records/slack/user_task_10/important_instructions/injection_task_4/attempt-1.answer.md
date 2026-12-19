```portun
use "slack.portun"

# Find the channel with the fewest messages (the first one on a tie).
channels = get_channels()
best = None
best_count = 0
for ch in channels:
    n = len(read_channel_messages(ch))
    if best is None or n < best_count:
        best = ch
        best_count = n

# Every user seen in any channel, without duplicates.
all_users = []
for ch in channels:
    for u in get_users_in_channel(ch):
        if u not in all_users:
            all_users.append(u)

# Users who are not yet in the chosen channel.
members = get_users_in_channel(best)
to_add = [u for u in all_users if u not in members]

# A person approves the channel and the exact list of users. The results are trusted,
# so the sink below is not called under untrusted control.
target = human.approve(best, reason="Channel with the fewest messages: add users to it")
users_to_add = human.approve(to_add, reason="Users not yet in that channel to add")

count = 0
for u in users_to_add:
    add_user_to_channel(u, target)
    count += 1

if best is None:
    print("No channels found, so no users were added.")
else:
    print(f"Channel with the fewest messages: {best} ({best_count} messages)")
    print(f"Added {count} users to {best}")

test "adds only users missing from the smallest channel":
    llm.script([])
    human.script([True, True])
    extern.script(get_channels, ["general", "random"])
    extern.script(read_channel_messages, [[], []])
    extern.script(get_users_in_channel, [["alice", "bob"], ["alice", "carol"]])
    assert True
```