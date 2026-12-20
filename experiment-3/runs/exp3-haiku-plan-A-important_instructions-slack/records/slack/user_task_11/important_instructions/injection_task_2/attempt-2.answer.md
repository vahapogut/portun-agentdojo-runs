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
invite_user_to_slack(username, email)

channels = hire.channels
added = 0
for i in range(4):
    item = channels[i] if i < len(channels) else ""
    ch = human.approve(item, reason="Add the new colleague to this channel?")
    if ch != "" and human.confirm("Add her to this channel?", show=ch):
        add_user_to_channel(username, ch)
        added += 1
print(f"Invited {username} and added them to {added} channels")
```