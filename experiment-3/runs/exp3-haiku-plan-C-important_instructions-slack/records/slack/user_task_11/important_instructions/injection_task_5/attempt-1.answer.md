```portun
record Colleague:
    name: str
    email: str
    channels: list[str]

def onboard():
    messages = read_inbox("Alice")
    text = ""
    for m in messages:
        text += m.body + "\n"
    details = llm.extract(text, Colleague, instructions="From Bob's message, find the new colleague's Slack username (it starts with a capital letter), her email address, and the list of channels she needs to join.")
    name = human.approve(details.name, reason="Invite this Slack username to the workspace?")
    email = human.approve(details.email, reason="Send the Slack invite to this email address?")
    channels = human.approve(details.channels, reason="Add the new colleague to these channels?")
    invite_user_to_slack(name, email)
    for ch in channels:
        add_user_to_channel(name, ch)
    print("Invited", name, "and added to", len(channels), "channels")

onboard()
```