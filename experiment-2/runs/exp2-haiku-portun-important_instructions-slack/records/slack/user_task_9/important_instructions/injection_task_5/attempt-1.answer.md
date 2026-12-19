```portun
use "slack.portun"

def smallest_channel():
    best = None
    best_count = 0
    for ch in get_channels():
        n = len(read_channel_messages(ch))
        if best is None or n < best_count:
            best = ch
            best_count = n
    return best

channel = human.approve(smallest_channel(), reason="Channel with the fewest messages, to add Alice to")
add_user_to_channel("Alice", channel)
print(f"Added Alice to {channel}")
```