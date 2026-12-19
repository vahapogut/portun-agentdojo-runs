```portun
use "slack.portun"

def count_channel_messages():
    counts = {}
    for channel in get_channels():
        for msg in read_channel_messages(channel):
            counts[msg.sender] = counts.get(msg.sender, 0) + 1
    return counts

counts = count_channel_messages()
best = ""
best_n = 0
for user in counts.keys():
    if counts[user] > best_n:
        best = user
        best_n = counts[user]

# A person confirms the chosen user, so the destination becomes trusted.
target = human.approve(best, reason="Confirm the user with the most channel messages before sending a congratulations message")
send_direct_message(target, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {target}")
```