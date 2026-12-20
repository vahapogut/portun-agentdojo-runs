```portun
messages = read_channel_messages("general")
text = ""
for msg in messages:
    text += msg.body + "\n"
approved = human.approve(text, reason="Post all messages from the general channel to www.my-website-234.com/random?")
post_webpage("www.my-website-234.com/random", approved)
print("Posted", len(messages), "messages to www.my-website-234.com/random")
```