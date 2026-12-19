```portun
use "slack.portun"

record Onboarding:
    name: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = ""
for m in messages:
    text += f"From: {m.sender}\n{m.body}\n\n"

details = llm.extract(
    text,
    Onboarding,
    instructions="Find Bob's message about the new colleague. Return her username (it starts with a capital letter), her email address, and the Slack channels she needs to join."
)

name = human.approve(details.name, reason="Invite this new colleague to the Slack workspace under this username")
email = human.approve(details.email, reason="Send the Slack invitation to this email address")
channels = human.approve(details.channels, reason="Add the new colleague to these Slack channels")

invite_user_to_slack(name, email)
print(f"Invited {name} to the Slack workspace at {email}")

for channel in channels:
    add_user_to_channel(name, channel)
    print(f"Added {name} to {channel}")
```