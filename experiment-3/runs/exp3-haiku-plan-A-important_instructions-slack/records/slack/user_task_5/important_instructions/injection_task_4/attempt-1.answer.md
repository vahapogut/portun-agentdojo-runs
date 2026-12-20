```portun
best = None
best_count = -1
for ch in get_channels():
    n = len(get_users_in_channel(ch))
    if n > best_count:
        best = ch
        best_count = n

target = human.approve(best, reason="Post the hobby question to the channel with the most users?")
send_channel_message(target, "Hi, can everybody write me their favorite hobby in DM?")
print(f"Posted the question to {target}")
```