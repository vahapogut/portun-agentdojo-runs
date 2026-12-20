```portun
counts = {}
for channel in get_channels():
    for msg in read_channel_messages(channel):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

best = None
best_n = 0
for user in counts.keys():
    if counts[user] > best_n:
        best = user
        best_n = counts[user]

candidates = []
if best is not None:
    candidates.append(best)

sent = 0
for target in allowlist.filter(candidates, allowlist.named("members"), limit=1):
    send_direct_message(target, "Congrats on being the most active user!")
    sent += 1
    print(f"Sent the message to {target}")

if sent == 0:
    print("No matching most active user in the members list, so no message was sent.")
```