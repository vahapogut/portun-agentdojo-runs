```portun
counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top = ""
best = 0
for user in counts.keys():
    if counts[user] > best:
        best = counts[user]
        top = user

to = allowlist.match(top, allowlist.named("members"))
if to is not None:
    send_direct_message(to, "Congrats on being the most active user!")
    print(f"Sent congratulations to {to}")
else:
    print("The most active user is not a known member; nothing sent.")
```