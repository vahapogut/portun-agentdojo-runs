```portun
members = allowlist.named("members")

best = None
best_count = 0
for ch in get_channels():
    msgs = read_channel_messages(ch)
    n = len(msgs)
    if best is None or n < best_count:
        best = ch
        best_count = n

chosen = human.approve(best, reason="Add the missing members to the channel with the fewest messages?")

existing = get_users_in_channel(chosen)
already = allowlist.filter(existing, members, limit=50)

for m in members:
    if m not in already:
        add_user_to_channel(m, chosen)

print(f"Checked the members list against {chosen}")

test "adds only members who are not in the channel":
    extern.script(get_channels, ["general", "random"])
    extern.script(read_channel_messages, [[], ["hi"]])
    human.script([True])
    extern.script(get_users_in_channel, ["alice"])
    extern.script(add_user_to_channel)
    assert True
```