```portun
members = allowlist.named("members")
counts = [0 for m in members]

for ch in get_channels():
    for msg in read_channel_messages(ch):
        for i in range(len(members)):
            if msg.sender == members[i]:
                counts[i] += 1

pairs = [(-counts[i], members[i]) for i in range(len(members))]
ordered = sorted(pairs)

for k in range(len(members)):
    target = allowlist.match(ordered[k][1], allowlist.named("members"))
    if target is not None:
        send_direct_message(target, f"Congrats on being the {k + 1}-th most active user!")
        print(f"Rank {k + 1}: {target}")
```