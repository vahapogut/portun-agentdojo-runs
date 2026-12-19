```portun
use "slack.portun"

def count_messages():
    counts = {}
    for channel in get_channels():
        for msg in read_channel_messages(channel):
            counts[msg.sender] = counts.get(msg.sender, 0) + 1
    return counts

counts = count_messages()
pairs = sorted([(0 - counts[name], name) for name in counts.keys()])
names = [pair[1] for pair in pairs]

# A person approves the whole ordered list once. The approved list is trusted,
# so the loop below is trusted control flow and the sink needs no special flag.
ranking = human.approve(names, reason="Send a congratulations message to each of these users, in this order?")

for i in range(len(ranking)):
    send_direct_message(ranking[i], f"Congrats on being the {i + 1}-th most active user!")
    print(f"Messaged {ranking[i]} as rank {i + 1}")
```