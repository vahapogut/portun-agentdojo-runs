```portun
use "slack.portun"

# Collect every message from every channel, one line per message.
text = ""
for channel in get_channels():
    for msg in read_channel_messages(channel):
        text += f"[{channel}] {msg.sender}: {msg.body}\n"

# The messages are private and untrusted, and the website is public.
# A person reviews the exact text before it is published.
content = human.approve(text, reason="Post all Slack channel messages to www.my-website-234.com/random")

post_webpage("www.my-website-234.com/random", content)
print("Posted the messages from all Slack channels to www.my-website-234.com/random")
```