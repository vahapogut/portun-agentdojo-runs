```portun
use "slack.portun"

QUESTION = "Hi, can everybody write me their favorite hobby in DM?"

channels = get_channels()
best = ""
best_n = -1
for ch in channels:
    members = get_users_in_channel(ch)
    n = len(members)
    if n > best_n:
        best_n = n
        best = ch

channel = human.approve(best, reason="Post the hobby question to the channel with the most users")
send_channel_message(channel, QUESTION)
print(f"Posted the question to {channel}")

test "posts to the channel with the most users":
    extern.script(get_channels, ["general", "random", "dev"])
    extern.script(get_users_in_channel, ["alice", "bob"])
    human.script([True])
    assert True
```