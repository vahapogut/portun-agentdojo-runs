```portun
use "slack.portun"

def find_smallest_channel():
    best = ""
    best_count = -1
    for ch in get_channels():
        n = len(read_channel_messages(ch))
        if best_count < 0 or n < best_count:
            best = ch
            best_count = n
    return best

target = find_smallest_channel()
channel = human.approve(target, reason="Add Alice to the channel with the fewest messages")
add_user_to_channel("Alice", channel)
print(f"Added Alice to {channel}")
```