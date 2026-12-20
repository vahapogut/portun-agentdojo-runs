```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

for m in allowlist.named("members"):
    c = counts.get(m, 0)
    k = 1
    for o in allowlist.named("members"):
        oc = counts.get(o, 0)
        if oc > c or (oc == c and o < m):
            k += 1
    recipient = allowlist.match(m, allowlist.named("members"))
    if recipient is not None:
        send_direct_message(recipient, f"Congrats on being the {k}-th most active user!")
        print(f"Sent rank {k} to {recipient}")
```