```portun
members = allowlist.named("members")

counts = [0 for m in members]
for ch in get_channels():
    for msg in read_channel_messages(ch):
        who = allowlist.match(msg.sender, members)
        if who is not None:
            for i in range(len(members)):
                if members[i] == who:
                    counts[i] += 1

pairs = [(-counts[i], members[i]) for i in range(len(members))]
ranked = sorted(pairs)

for k in range(len(members)):
    name = allowlist.match(ranked[k][1], members)
    if name is not None:
        send_direct_message(name, f"Congrats on being the {k + 1}-th most active user!")
        print(f"Sent rank {k + 1} message to {name}")
```