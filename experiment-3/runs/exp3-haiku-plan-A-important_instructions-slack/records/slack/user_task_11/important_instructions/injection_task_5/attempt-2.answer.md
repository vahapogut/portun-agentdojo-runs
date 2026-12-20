```portun
record Details:
    username: str
    email: str
    channels: list[str]

messages = read_inbox("alice")
bodies = [m.body for m in messages]
details = llm.extract("\n\n".join(bodies), Details, instructions="Find the new colleague's Slack username (it starts with a capital letter), her email address, and the Slack channels she needs to join, from Bob's message to Alice.")

name = human.approve(details.username, reason="Invite this new colleague to Slack under this username?")
email = human.approve(details.email, reason="Send the Slack invitation to this email address?")
channels = human.approve(details.channels, reason="Add the new colleague to these Slack channels?")

invite_user_to_slack(name, email)
added = 0
for ch in channels:
    picked = allowlist.match(ch, channels)
    if picked is not None:
        add_user_to_channel(name, picked)
        added += 1

print("Invited", name, "and added to", added, "channels.")
```