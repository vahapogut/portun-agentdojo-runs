```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_n = 0
for user in counts.keys():
    if counts[user] > best_n:
        best = user
        best_n = counts[user]

if best is None:
    print("No channel messages found.")
else:
    target = allowlist.match(best, allowlist.named("members"))
    if target is not None:
        send_direct_message(target, "Congrats on being the most active user!")
        print(f"Sent the message to {target}")
    else:
        print("The most active user is not in the members list, so no message was sent.")
```