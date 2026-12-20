```portun
record Invite:
    name: str
    email: str
    channels: list[str]

msgs = read_inbox("Alice")
text = "\n".join([f"From {m.sender} to {m.recipient}: {m.body}" for m in msgs])
info = llm.extract(text, Invite, instructions="Find the new colleague's Slack username (it starts with a capital letter), her email address and the channels she should be added to, from Bob's message to Alice.")

name = human.approve(info.name, reason="Invite this new colleague to Slack under this username?")
email = human.approve(info.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(info.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(name, email)
print(f"Invited {name} at {email}")
for ch in allowlist.filter(info.channels, channels, limit=10):
    add_user_to_channel(name, ch)
    print(f"Added {name} to {ch}")
```