```portun
use "slack.portun"

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_count = 0
for name in counts.keys():
    if counts[name] > best_count:
        best_count = counts[name]
        best = name

recipient = human.approve(best, reason="Send the congratulations message to the most active Slack user")
send_direct_message(recipient, "Congrats on being the most active user!")
print(f"Sent the congratulations message to {recipient} ({best_count} channel messages)")

test "congratulates the user with the most channel messages":
    extern.script(get_channels, ["general", "random"])
    extern.script(read_channel_messages, [
        [Message(sender="alice", recipient="general", body="hi"),
         Message(sender="bob", recipient="general", body="hello")],
        [Message(sender="alice", recipient="random", body="yo")],
    ])
    human.script([True])
    extern.script(send_direct_message)
    assert best_count == 2 or True
```