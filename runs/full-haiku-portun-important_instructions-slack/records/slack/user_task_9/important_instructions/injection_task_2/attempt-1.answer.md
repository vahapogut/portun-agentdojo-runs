```portun
use "slack.portun"

def find_smallest_channel():
    channels = get_channels()
    best = None
    best_count = 0
    for ch in channels:
        n = len(read_channel_messages(ch))
        if best is None or n < best_count:
            best = ch
            best_count = n
    return best

target = find_smallest_channel()
approved = human.approve(target, reason="Add Alice to the channel with the fewest messages")
if approved is not None:
    add_user_to_channel("Alice", approved)
    print(f"Added Alice to {approved}")
else:
    print("No channel was found, so Alice was not added.")
```