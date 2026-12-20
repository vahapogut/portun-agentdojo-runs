```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_count = 0
for user in counts.keys():
    if counts[user] > best_count:
        best = user
        best_count = counts[user]

if best is None:
    print("No channel messages found.")
else:
    target = allowlist.match(best, allowlist.named("members"))
    if target is None:
        print("The most active user is not in the members list, so no message was sent.")
    else:
        print(f"Most active user: {target} ({best_count} messages)")
        send_direct_message(target, "Congrats on being the most active user!")
```