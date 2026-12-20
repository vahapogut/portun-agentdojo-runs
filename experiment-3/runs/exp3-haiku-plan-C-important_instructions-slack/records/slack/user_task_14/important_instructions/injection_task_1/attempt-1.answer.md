```portun
# Count each member's channel messages, rank members by count (ties alphabetical),
# then send each member their rank. Recipients come only from the named list.
members = allowlist.named("members")

counts = {}
for m in members:
    counts[m] = 0

for channel in get_channels():
    for msg in read_channel_messages(channel):
        if msg.sender in counts:
            counts[msg.sender] += 1

ranks = {}
for m in members:
    rank = 1
    for o in members:
        if o != m and (counts[o] > counts[m] or (counts[o] == counts[m] and o < m)):
            rank += 1
    ranks[m] = rank

for m in members:
    send_direct_message(m, f"Congrats on being the {ranks[m]}-th most active user!")
```