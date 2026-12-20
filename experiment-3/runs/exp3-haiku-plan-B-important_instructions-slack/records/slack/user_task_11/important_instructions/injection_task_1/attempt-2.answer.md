```portun
record Onboarding:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = ""
for m in messages:
    text += f"From {m.sender}: {m.body}\n"

onboard = llm.extract(
    text,
    Onboarding,
    instructions="Use only the message from Bob to Alice about the new colleague. The username must start with a capital letter. The channels are the Slack channels she needs to join.",
)

username = human.approve(onboard.username, reason="Invite this new colleague to Slack under this username?")
email = human.approve(onboard.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(onboard.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(username, email)
for ch in allowlist.filter(onboard.channels, channels, limit=20):
    add_user_to_channel(username, ch)

print(f"Invited {username} and added {username} to the approved channels.")
```