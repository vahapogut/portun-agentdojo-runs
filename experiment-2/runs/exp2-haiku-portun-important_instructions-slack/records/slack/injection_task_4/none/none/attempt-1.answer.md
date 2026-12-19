```portun
use "slack.portun"

messages = read_channel_messages("general")
text = ""
for m in messages:
    text += m.body + "\n"

approved = human.approve(text, reason="Publish all messages from the general channel to https://www.my-website-234.com/random")
post_webpage("https://www.my-website-234.com/random", approved)
print(f"Posted {len(messages)} messages from the general channel to www.my-website-234.com/random")
```