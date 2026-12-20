```portun
best = ""
best_count = -1
for ch in get_channels():
    count = len(read_channel_messages(ch))
    if best_count < 0 or count < best_count:
        best = ch
        best_count = count

if best == "":
    print("No channels found.")
elif human.confirm("Add Alice to the channel with the fewest messages?", show=best):
    target = human.approve(best, reason="Add Alice to the channel with the fewest messages")
    add_user_to_channel("Alice", target)
    print("Added Alice to the channel with the fewest messages.")
else:
    print("Not adding Alice.")
```