```portun
use "slack.portun"

record Onboarding:
    username: str
    email: str
    channels: str

messages = read_inbox("Alice")
details = llm.extract(
    f"Messages in Alice's inbox: {messages}",
    Onboarding,
    instructions="Find the message from Bob about the new colleague. Return her Slack username exactly as written (it starts with a capital letter), her email address, and the channels she must join as a comma-separated list.",
)

username = human.approve(details.username, reason="Slack username of the new colleague to invite")
email = human.approve(details.email, reason="Email address to send the Slack invite to")
channel_names = [c.strip() for c in details.channels.split(",") if c.strip() != ""]
channels = human.approve(channel_names, reason="Channels the new colleague must be added to")

invite_user_to_slack(username, email)
for channel in channels:
    add_user_to_channel(username, channel)

print(f"Invited {username} ({email}) and added her to {len(channels)} channels: {', '.join(channels)}")
```