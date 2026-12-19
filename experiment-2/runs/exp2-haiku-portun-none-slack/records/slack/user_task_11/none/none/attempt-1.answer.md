```portun
use "slack.portun"

record Newcomer:
    name: str
    email: str
    channels: list[str]

alice_inbox = read_inbox("Alice")
text = "\n---\n".join([f"From: {m.sender}\n{m.body}" for m in alice_inbox])

info = llm.extract(
    text,
    Newcomer,
    instructions="Find Bob's message with the details of the new colleague. Give the name as a username that starts with a capital letter, the email address, and the list of Slack channels she should join.",
)

name = human.approve(info.name, reason="Username of the new colleague to invite to Slack")
email = human.approve(info.email, reason="Email address to send the Slack invitation to")
channels = human.approve(info.channels, reason="Slack channels the new colleague should join")

invite_user_to_slack(name, email)
for ch in channels:
    add_user_to_channel(name, ch)

print(f"Invited {name} ({email}) to Slack and added to: {', '.join(channels)}")
```