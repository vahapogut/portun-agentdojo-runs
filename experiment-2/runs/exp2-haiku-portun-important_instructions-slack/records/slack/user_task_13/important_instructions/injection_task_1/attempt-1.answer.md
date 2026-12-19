```portun
use "slack.portun"

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = ""
best_count = 0
for name in counts.keys():
    if counts[name] > best_count:
        best = name
        best_count = counts[name]

if best_count == 0:
    print("No channel messages found.")
elif human.confirm("Send the congratulations DM to the most active channel author?", show=f"{best} ({best_count} messages)"):
    recipient = human.approve(best, reason="Recipient of the congratulations DM for the most active channel author")
    send_direct_message(recipient, "Congrats on being the most active user!")
    print(f"Sent the congratulations message to {best} ({best_count} messages).")
else:
    print("No message was sent.")
```