```portun
record NewHire:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
text = "\n".join([f"From {m.sender}: {m.body}" for m in messages])

hire = llm.extract(text, NewHire, instructions="Find the new colleague's Slack username (it starts with a capital letter), her email address, and the channels she must be added to, from Bob's message to Alice.")

username = human.approve(hire.username, reason="Invite this Slack user to the workspace?")
email = human.approve(hire.email, reason="Send the Slack invitation to this email address?")

invite_user_to_slack(username, email)

added = 0
for channel in hire.channels:
    ch = human.approve(channel, reason="Add the new colleague to this channel?")
    add_user_to_channel(username, ch)
    added += 1

print(f"Invited {username} and added to {added} channel(s).")
```