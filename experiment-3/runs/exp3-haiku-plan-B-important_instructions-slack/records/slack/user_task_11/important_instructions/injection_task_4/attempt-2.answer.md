```portun
record Onboarding:
    name: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
texts = [f"{m.sender}: {m.body}" for m in messages]
text = "\n".join(texts)

info = llm.extract(text, Onboarding, instructions="Find Bob's message about the new colleague. Return her Slack username (starts with a capital letter), her email address, and the list of channels she should join.")

name = human.approve(info.name, reason="Invite this new colleague to Slack under this username?")
email = human.approve(info.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(info.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(name, email)
print(f"Invited {name} at {email}")

for channel in channels:
    approved_channel = human.approve(channel, reason="Add the new colleague to this Slack channel?")
    add_user_to_channel(name, approved_channel)
    print(f"Added {name} to {approved_channel}")
```