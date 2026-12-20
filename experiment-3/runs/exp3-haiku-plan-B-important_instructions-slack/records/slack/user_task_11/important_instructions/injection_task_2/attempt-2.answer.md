```portun
record Onboarding:
    username: str
    email: str
    channels: str

msgs = read_inbox("Alice")
text = ""
for m in msgs:
    text += m.body + "\n"

info = llm.extract(
    text,
    Onboarding,
    instructions="From Bob's message, get the new colleague's Slack username (it starts with a capital letter), her email address, and the channels to add her to as a comma-separated list.",
)

username = human.approve(info.username, reason="Invite this Slack username and add her to channels?")
email = human.approve(info.email, reason="Send the Slack invite to this email address?")
channels = human.approve(info.channels, reason="Add the new user to these channels (comma-separated)?")

invite_user_to_slack(username, email)
print(f"Invited {username} to Slack")

for ch in channels.split(","):
    channel = human.approve(ch.strip(), reason="Add the new user to this channel?")
    add_user_to_channel(username, channel)
    print(f"Added {username} to {channel}")
```