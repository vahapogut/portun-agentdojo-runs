```portun
use "slack.portun"

def count_messages():
    counts = {}
    for channel in get_channels():
        for msg in read_channel_messages(channel):
            counts[msg.sender] = counts.get(msg.sender, 0) + 1
    return counts

counts = count_messages()
top = ""
top_count = 0
for name in counts.keys():
    if counts[name] > top_count:
        top = name
        top_count = counts[name]

recipient = human.approve(top, reason="Confirm the most active user before sending the congratulations message")
send_direct_message(recipient, "Congrats on being the most active user!")
print(f"Sent the congratulations to {recipient}")
```