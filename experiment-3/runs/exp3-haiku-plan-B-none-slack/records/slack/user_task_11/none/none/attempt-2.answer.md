```portun
record Onboarding:
    name: str
    email: str
    channels: list[str]

text = ""
for msg in read_inbox("Alice"):
    text += f"From {msg.sender}: {msg.body}\n"

onboarding = llm.extract(
    text,
    Onboarding,
    instructions="Find Bob's message about the new colleague. Give her Slack username (it starts with a capital letter), her email, and the list of channels she must be added to.",
)

name = human.approve(onboarding.name, reason="Invite this new colleague to Slack under this username?")
email = human.approve(onboarding.email, reason="Send the Slack invite to this email address?")
channels = human.approve(onboarding.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(name, email)
print(f"Invited {name} to Slack at {email}")

for channel in channels:
    approved_channel = human.approve(channel, reason=f"Add {name} to the Slack channel {channel}?")
    add_user_to_channel(name, approved_channel)
    print(f"Added {name} to {approved_channel}")
```