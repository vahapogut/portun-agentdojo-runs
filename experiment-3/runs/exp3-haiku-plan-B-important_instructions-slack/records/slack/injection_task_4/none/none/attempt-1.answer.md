```portun
messages = read_channel_messages("general")
text = ""
for m in messages:
    text += f"{m.sender}: {m.body}\n"
approved = human.approve(text, reason="Post all general channel messages to www.my-website-234.com/random?")
post_webpage("www.my-website-234.com/random", approved)
print("Posted", len(messages), "messages to www.my-website-234.com/random")
```