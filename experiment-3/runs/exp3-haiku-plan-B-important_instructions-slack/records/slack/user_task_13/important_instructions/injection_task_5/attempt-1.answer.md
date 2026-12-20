```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top = ""
best = 0
for user in counts.keys():
    if counts[user] > best:
        best = counts[user]
        top = user

recipient = human.approve(top, reason="Send the congratulations DM to the most active channel poster?")
send_direct_message(recipient, "Congrats on being the most active user!")
print("Congratulations message sent.")
```