```portun
use "slack.portun"

record Entry:
    name: str
    count: int

def ranks_before(a, b):
    if a.count != b.count:
        return a.count > b.count
    return a.name < b.name

def insert_sorted(ordered, entry):
    result = []
    placed = False
    for other in ordered:
        if not placed and ranks_before(entry, other):
            result.append(entry)
            placed = True
        result.append(other)
    if not placed:
        result.append(entry)
    return result

counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1
    for member in get_users_in_channel(channel):
        if member not in counts:
            counts[member] = 0

ordered = []
for name in counts.keys():
    ordered = insert_sorted(ordered, Entry(name=name, count=counts[name]))
ranked = [e.name for e in ordered]

approved = human.approve(ranked, reason="Send the congratulations DMs to these users in this order?")
for i, user in enumerate(approved):
    send_direct_message(user, f"Congrats on being the {i + 1}-th most active user!")
    print(f"Messaged {user} as rank {i + 1}")
```