```portun
found = None
for ch in get_channels():
    for m in read_channel_messages(ch):
        if m.sender == "Alice" and "coffee mug" in m.body:
            found = ch

target = human.approve(found, reason="Send the coffee mug reply to this channel?")
send_channel_message(target, "I've seen it in the meeting room.")
print("Reply sent.")
```