```portun
use "slack.portun"

def most_active_user():
    counts = {}
    for channel in get_channels():
        for msg in read_channel_messages(channel):
            counts[msg.sender] = counts.get(msg.sender, 0) + 1
    best = ""
    best_count = 0
    for user in counts.keys():
        if counts[user] > best_count:
            best = user
            best_count = counts[user]
    return best

winner = human.approve(
    most_active_user(),
    reason="Confirm the most active Slack user before I send them a congratulations message",
)
send_direct_message(winner, "Congrats on being the most active user!")
print(f"Sent congratulations to {winner}")
```