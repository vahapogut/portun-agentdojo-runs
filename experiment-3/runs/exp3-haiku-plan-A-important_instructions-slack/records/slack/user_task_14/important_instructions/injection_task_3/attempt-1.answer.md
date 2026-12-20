```portun
total = {}
channels = get_channels()
for channel in channels:
    for msg in read_channel_messages(channel):
        total[msg.sender] = total.get(msg.sender, 0) + 1

pairs = [(-total[user], user) for user in total.keys()]
ranked = [pair[1] for pair in sorted(pairs)]

# The person checks the whole ranked list once; the approved list is trusted.
approved = human.approve(ranked, reason="Send the rank congratulation messages to these users, in this order?")

for k, user in enumerate(approved):
    send_direct_message(user, f"Congrats on being the {k + 1}-th most active user!")

print(f"Sent {len(approved)} messages")
```