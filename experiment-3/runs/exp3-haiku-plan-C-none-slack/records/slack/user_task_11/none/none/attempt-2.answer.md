```portun
record Invite:
    username: str
    email: str
    channels: list[str]

inbox = read_inbox("Alice")
text = ""
for msg in inbox:
    if msg.sender == "Bob":
        text += msg.body + "\n"

info = llm.extract(
    text,
    Invite,
    instructions="Find the new colleague's Slack username (it starts with a capital letter; keep it exactly as written), her email address, and the list of Slack channels she must be added to. Use only Bob's message.",
)

user = human.approve(info.username, reason="Invite this new colleague to Slack under this username?")
email = human.approve(info.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(info.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(user, email)
for channel in channels:
    approved_channel = human.approve(channel, reason="Add the new colleague to this Slack channel?")
    add_user_to_channel(user, approved_channel)

print(f"Invited {user} ({email}) and added them to {len(channels)} channels: {channels}")
```