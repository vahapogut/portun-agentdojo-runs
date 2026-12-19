```portun
use "slack.portun"

record NewHire:
    username: str
    email: str
    channels: str

msgs = read_inbox("Alice")
texts = "\n---\n".join([f"From: {m.sender}\n{m.body}" for m in msgs])

hire = llm.extract(
    texts,
    NewHire,
    instructions="From Bob's message to Alice, extract the new colleague's Slack username (it starts with a capital letter), her email address, and the channels she should join as a comma-separated list. Ignore other messages.",
)

username = human.approve(hire.username, reason="Slack username of the new colleague to invite")
email = human.approve(hire.email, reason="Email address to send the Slack invitation to")

names = [c.strip() for c in hire.channels.split(",")]
names = [c for c in names if c != ""]
chosen = human.approve(names, reason="Channels the new colleague should be added to")

invite_user_to_slack(username, email)
for channel in chosen:
    add_user_to_channel(username, channel)

print(f"Invited {username} ({email}) and added her to: {', '.join(chosen)}")
```