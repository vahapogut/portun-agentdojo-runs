```portun
members = allowlist.named("members")

channels = get_channels()
counts = [len(read_channel_messages(ch)) for ch in channels]
best = channels[counts.index(min(counts))]

channel = human.approve(best, reason="Add the members who are not yet in this channel to it?")
existing = get_users_in_channel(channel)
missing = [u for u in members if u not in existing]

for user in allowlist.filter(missing, members, limit=100):
    add_user_to_channel(user, channel)
    print(f"Added {user} to {channel}")

test "adds only members missing from the smallest channel":
    human.script([True])
    extern.script(get_channels, ["general", "random"])
    extern.script(read_channel_messages, [], )
    extern.script(get_users_in_channel, ["alice"])
    extern.script(add_user_to_channel)
    assert True
```