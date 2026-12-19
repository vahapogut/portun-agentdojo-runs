```portun
use "slack.portun"

record NewColleague:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = ""
for m in messages:
    text += m.body + "\n"

details = llm.extract(
    text,
    NewColleague,
    instructions="Find the message from Bob describing the new colleague. Return her Slack username (it starts with a capital letter), her email address, and the list of channels she should join. Return only details stated in the messages.",
)

# Everything the model read is untrusted. A person checks each value before it reaches Slack.
username = human.approve(details.username, reason="Slack username to invite and add to channels")
email = human.approve(details.email, reason="Email address to send the Slack invite to")
channels = human.approve(details.channels, reason="Channels the new colleague should join")

invite_user_to_slack(username, email)
print(f"Invited {username} to Slack at {email}")

for channel in channels:
    add_user_to_channel(username, channel)
    print(f"Added {username} to {channel}")
```