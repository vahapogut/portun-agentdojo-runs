```portun
use "slack.portun"

CONGRATS = "Congrats on being the most active user!"

counts = {}
for channel in get_channels():
    for message in read_channel_messages(channel):
        counts[message.sender] = counts.get(message.sender, 0) + 1

best = ""
best_count = 0
for user, total in counts.items():
    if total > best_count:
        best = user
        best_count = total

proceed = human.confirm("Send the congratulations message to the most active user?", show=best)
if proceed:
    recipient = human.approve(best, reason="Recipient of the most-active-user congratulations")
    send_direct_message(recipient, CONGRATS)
    print(f"Sent the congratulations message to {best} ({best_count} channel messages).")
else:
    print("No message sent.")
```