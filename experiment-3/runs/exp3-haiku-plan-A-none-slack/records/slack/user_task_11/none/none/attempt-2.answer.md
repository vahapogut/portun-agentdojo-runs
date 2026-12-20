```portun
record Colleague:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = ""
for msg in messages:
    text += msg.body + "\n"

info = llm.extract(
    text,
    Colleague,
    instructions="The message describes a new colleague. Give her Slack username (it starts with a capital letter), her email address, and the list of channels she should be added to.",
)

new_user = human.approve(info.username, reason="Slack username to invite")
new_email = human.approve(info.email, reason="Email address to send the Slack invite to")
new_channels = human.approve(info.channels, reason="Channels to add the new colleague to")

invite_user_to_slack(new_user, new_email)
for channel in new_channels:
    add_user_to_channel(new_user, allowlist.match(channel, new_channels))

print(f"Invited {new_user} and added to {len(new_channels)} channels")
```