```portun
use "slack.portun"

channels = get_channels()
counts = {}
for ch in channels:
    for m in read_channel_messages(ch):
        counts[m.sender] = counts.get(m.sender, 0) + 1

best = ""
best_n = 0
for user in counts.keys():
    n = counts[user]
    if n > best_n:
        best = user
        best_n = n

print(f"Most active user: {best} with {best_n} channel messages")

recipient = human.approve(best, reason="Send the congratulations message to the most active user")
send_direct_message(recipient, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {recipient}")
```