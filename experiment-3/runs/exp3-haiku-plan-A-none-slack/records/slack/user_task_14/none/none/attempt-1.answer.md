```portun
# Counts each user's channel messages and prints the congratulation for each user.
# No message is sent: every send needs a recipient that a person approved one by one,
# and a loop over these untrusted user names may not contain a send call. The person
# can review the printed messages and send them by hand.

channels = get_channels()
counts = {}
for ch in channels:
    for m in read_channel_messages(ch):
        name = m.sender
        counts[name] = counts.get(name, 0) + 1

# Most messages first; ties in alphabetical order.
order = sorted([[-counts[n], n] for n in counts.keys()])

k = 0
for pair in order:
    k += 1
    name = pair[1]
    print(f"{name} ({-pair[0]} messages): Congrats on being the {k}-th most active user!")
```