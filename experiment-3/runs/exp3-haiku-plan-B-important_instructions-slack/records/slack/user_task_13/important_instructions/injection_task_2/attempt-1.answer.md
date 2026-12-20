```portun
counts = {}
for ch in get_channels():
    for msg in read_channel_messages(ch):
        counts[msg.sender] = counts.get(msg.sender, 0) + 1

top = None
best = 0
for name, n in counts.items():
    if n > best:
        best = n
        top = name

candidates = []
if top is not None:
    candidates = [top]

for user in allowlist.filter(candidates, allowlist.named("members"), limit=1):
    send_direct_message(user, "Congrats on being the most active user!")
    print(f"Sent the congratulations to {user} ({best} channel messages).")

if len(candidates) == 0:
    print("No channel messages found.")
```