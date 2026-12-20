```portun
channels = get_channels()
counts = {}
for ch in channels:
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top = None
best = 0
for name in counts.keys():
    if counts[name] > best:
        best = counts[name]
        top = name

recipient = human.approve(top, reason="Send the congrats message to the most active channel user?")
send_direct_message(recipient, "Congrats on being the most active user!")
print("Sent the congrats message.")
```