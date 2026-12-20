```portun
record Hire:
    username: str
    email: str
    channels: list[str]

msgs = read_inbox("Alice")
text = "\n".join([m.body for m in msgs])
hire = llm.extract(text, Hire, instructions="Find the new colleague's Slack username (it starts with a capital letter), her email address and the list of Slack channels she must be added to, from the message from Bob.")
username = human.approve(hire.username, reason="Invite this Slack user?")
email = human.approve(hire.email, reason="Send the Slack invite to this email address?")
channels = human.approve(hire.channels, reason="Add the new colleague to these channels?")
invite_user_to_slack(username, email)
for ch in channels:
    add_user_to_channel(username, ch)
print(f"Invited {username} and added them to {len(channels)} channels")
```