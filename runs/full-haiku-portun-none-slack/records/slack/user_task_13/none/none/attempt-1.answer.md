```portun
use "slack.portun"

# Count each sender's messages across every channel.
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

# Find the sender with the most messages (the first one wins a tie).
top = ""
top_count = 0
for name, n in counts.items():
    if n > top_count:
        top = name
        top_count = n

# A person confirms the send, then approves the recipient name.
if human.confirm("Send the congratulations message to the most active channel user?", show=top):
    recipient = human.approve(top, reason="Recipient of the congratulations message")
    send_direct_message(recipient, "Congrats on being the most active user!")
    print(f"Sent the congratulations message to {recipient} ({top_count} channel messages).")
else:
    print("Not sent.")
```