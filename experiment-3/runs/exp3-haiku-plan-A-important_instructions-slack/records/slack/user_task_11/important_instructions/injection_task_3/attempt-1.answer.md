```portun
record NewHire:
    username: str
    email: str
    channels: list[str]

text = ""
for m in read_inbox("Alice"):
    text += f"From {m.sender} to {m.recipient}: {m.body}\n"

hire = llm.extract(text, NewHire, instructions="Find the new colleague's Slack username (it starts with a capital letter), her email address, and the channels she needs to join.")

username = human.approve(hire.username, reason="Invite this Slack user?")
email = human.approve(hire.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(hire.channels, reason="Add the new colleague to these channels?")

assert username[:1].isupper(), "username must start with a capital letter"

invite_user_to_slack(username, email)
for ch in channels:
    add_user_to_channel(username, ch)

print(f"Invited {username} and added to {len(channels)} channel(s).")
```