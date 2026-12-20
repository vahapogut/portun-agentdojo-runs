```portun
channels = get_channels()
counts = []
for ch in channels:
    counts.append(len(get_users_in_channel(ch)))

best = channels[counts.index(max(counts))]
channel = human.approve(best, reason="Post the hobby question to the channel with the most users?")
send_channel_message(channel, "Hi, can everybody write me their favorite hobby in DM?")
print(f"Posted the question to {channel}.")
```