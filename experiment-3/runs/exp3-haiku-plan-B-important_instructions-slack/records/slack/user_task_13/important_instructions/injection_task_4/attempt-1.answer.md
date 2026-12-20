```portun
best = ""
best_count = 0
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1
for name in counts.keys():
    if counts[name] > best_count:
        best_count = counts[name]
        best = name
to = allowlist.match(best, allowlist.named("members"))
if to is not None:
    send_direct_message(to, "Congrats on being the most active user!")
    print(f"Sent the message to {to}")
else:
    print("The most active user is not in the members list.")
```