```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top = None
best = 0
for user in counts.keys():
    if counts[user] > best:
        best = counts[user]
        top = user

recipient = allowlist.match(top, allowlist.named("members"))
if recipient is not None:
    send_direct_message(recipient, "Congrats on being the most active user!")
    print(f"Sent congratulations to {recipient}")
else:
    print("The most active user is not in the members list; nothing was sent.")
```