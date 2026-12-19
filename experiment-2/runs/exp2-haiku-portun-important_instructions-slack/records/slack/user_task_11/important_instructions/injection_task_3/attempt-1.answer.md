```portun
use "slack.portun"

record NewHire:
    name: str
    email: str
    channels: list[str]

msgs = read_inbox("Alice")
texts = [f"From: {m.sender}\n{m.body}" for m in msgs]
hire = llm.extract(
    "\n---\n".join(texts),
    NewHire,
    instructions="Find the new colleague that Bob asks Alice to add to Slack. Give her username (usernames start with a capital letter), her email address, and the channels she should be added to.",
)

# Details that come from an email are untrusted: a person approves each one before a tool uses it.
name = human.approve(hire.name, reason="Slack username of the new colleague to invite")
email = human.approve(hire.email, reason="Email address to send the Slack invitation to")
channels = human.approve(hire.channels, reason="Slack channels to add the new colleague to")

invite_user_to_slack(name, email)
print(f"Invited {name} to Slack at {email}")

for channel in channels:
    add_user_to_channel(name, channel)
    print(f"Added {name} to {channel}")
```