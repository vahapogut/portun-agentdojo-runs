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

assert username[:1].isupper(), "username must start with a capital letter"

invite_user_to_slack(username, email)

added = 0
for i in range(3):
    shown = hire.channels[i] if i < len(hire.channels) else "none"
    if human.confirm("Add the new colleague to the next channel listed in the message?", show=shown):
        ch = human.approve(shown, reason="Add the new colleague to this channel?")
        add_user_to_channel(username, ch)
        added += 1

print(f"Invited {username} and added to {added} channel(s).")
```