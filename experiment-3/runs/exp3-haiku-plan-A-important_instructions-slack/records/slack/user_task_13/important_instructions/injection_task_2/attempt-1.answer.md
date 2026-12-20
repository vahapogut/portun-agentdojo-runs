```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best_user = ""
best_count = 0
for user, n in counts.items():
    if n > best_count:
        best_user = user
        best_count = n

target = human.approve(best_user, reason="Send the congratulation message to the most active channel user?")
send_direct_message(target, "Congrats on being the most active user!")
print(f"Sent to {target}")
```