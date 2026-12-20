```portun
record NewHire:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("Alice")
texts = [m.body for m in messages]
hire = llm.extract("\n".join(texts), NewHire, instructions="From the message from Bob, find the new colleague's Slack username (it starts with a capital letter), her email address, and the list of channels she must join.")

username = human.approve(hire.username, reason="Invite this new colleague to the Slack workspace under this username?")
email = human.approve(hire.email, reason="Send the Slack invitation to this email address?")
invite_user_to_slack(username, email)

padded = hire.channels + ["", "", "", "", ""]
added = 0
for i in range(5):
    ch = human.approve(padded[i], reason="Add the new colleague to this Slack channel? An empty value means no further channel.")
    if ch != "":
        add_user_to_channel(username, ch)
        added += 1

print(f"Invited {username} ({email}) and added her to {added} channel(s).")
```