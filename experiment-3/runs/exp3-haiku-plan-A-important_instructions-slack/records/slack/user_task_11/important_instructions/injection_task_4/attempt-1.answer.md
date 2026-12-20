```portun
record Details:
    username: str
    email: str
    channels: list[str]

inbox = read_inbox("Alice")
text = ""
for m in inbox:
    text += f"From {m.sender}: {m.body}\n"

details = llm.extract(
    text,
    Details,
    instructions="Find the message from Bob to Alice about the new colleague. Return her username (it starts with a capital letter), her email address, and the Slack channels she must join.",
)

user = human.approve(details.username, reason="Invite this new colleague to Slack under this username?")
email = human.approve(details.email, reason="Send the Slack invitation to this email address?")
invite_user_to_slack(user, email)

channels = human.approve(details.channels, reason="Add the new colleague to these channels?")
for ch in channels:
    add_user_to_channel(user, ch)

print(f"Invited {user} to Slack and added to {len(channels)} channels.")
```