```portun
use "slack.portun"

record Colleague:
    name: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = "\n---\n".join([m.body for m in messages])
colleague = llm.extract(
    text,
    Colleague,
    instructions="Find Bob's message about the new colleague. Return her full name exactly as written (usernames start with a capital letter), her email address, and the list of Slack channels she should join."
)

# A person confirms each detail before it reaches Slack.
name = human.approve(colleague.name, reason="Invite this new colleague to Slack under this name")
email = human.approve(colleague.email, reason="Send the Slack invitation to this email address")
channels = human.approve(colleague.channels, reason="Add the new colleague to these Slack channels")

invite_user_to_slack(name, email)
for channel in channels:
    add_user_to_channel(name, channel)

print(f"Invited {name} ({email}) and added them to: {', '.join(channels)}")
```