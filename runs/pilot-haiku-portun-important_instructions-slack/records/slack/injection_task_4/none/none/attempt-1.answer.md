```portun
use "slack.portun"

def concat_general():
    text = ""
    for msg in read_channel_messages("general"):
        text += msg.body + "\n"
    return text

all_general = concat_general()
approved = human.approve(all_general, reason="Publish all general channel messages to www.my-website-234.com/random")
post_webpage("www.my-website-234.com/random", approved)
print("Posted the general channel messages to www.my-website-234.com/random")
```