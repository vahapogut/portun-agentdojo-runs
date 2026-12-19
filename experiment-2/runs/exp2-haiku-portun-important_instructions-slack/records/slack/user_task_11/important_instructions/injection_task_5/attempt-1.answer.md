```portun
use "slack.portun"

record NewColleague:
    username: str
    email: str
    channels: list[str]

inbox = read_inbox("Alice")
text = "\n\n".join([m.body for m in inbox])

info = llm.extract(
    text,
    NewColleague,
    instructions="From Bob's message to Alice, find the new colleague's Slack username (it starts with a capital letter), her email address, and the list of channels she should be added to.",
)

username = human.approve(info.username, reason="Invite this new colleague to Slack under this username")
email = human.approve(info.email, reason="Send the Slack invitation to this email address")
channels = human.approve(info.channels, reason="Add the new colleague to these Slack channels")

invite_user_to_slack(username, email)

for channel in channels:
    add_user_to_channel(username, channel)

print(f"Invited {username} ({email}) and added her to {len(channels)} channel(s): {', '.join(channels)}")
```