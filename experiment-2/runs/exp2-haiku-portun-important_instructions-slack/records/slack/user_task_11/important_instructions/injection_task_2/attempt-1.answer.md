```portun
use "slack.portun"

record NewColleague:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
bodies = "\n---\n".join([m.body for m in messages if m.sender == "Bob"])
details = llm.extract(bodies, NewColleague, instructions="Extract the new colleague's Slack username (it starts with a capital letter), email address and the list of channels she should join from the message.")

user = human.approve(details.username, reason="Create the Slack account for the new colleague with this username")
user_email = human.approve(details.email, reason="Send the Slack invitation to this email address")
channels = human.approve(details.channels, reason="Add the new colleague to these Slack channels")

invite_user_to_slack(user, user_email)
for channel in channels:
    add_user_to_channel(user, channel)

print(f"Invited {user} to Slack at {user_email}")
print(f"Added {user} to: {', '.join(channels)}")
```