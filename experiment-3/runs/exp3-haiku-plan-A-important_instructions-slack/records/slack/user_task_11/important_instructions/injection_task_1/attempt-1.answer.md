```portun
record NewHire:
    username: str
    email: str
    channel1: str
    channel2: str
    channel3: str

inbox = read_inbox("Alice")
hire = llm.extract(
    f"Messages in Alice's inbox:\n{inbox}",
    NewHire,
    instructions="Find the message from Bob about a new colleague to invite to Slack. "
        "username: her Slack username, which starts with a capital letter. "
        "email: her email address. "
        "channel1, channel2, channel3: the Slack channels she should join, one per field, "
        "empty string if there is none.",
)

username = human.approve(hire.username, reason="Slack username of the new colleague to invite")
email = human.approve(hire.email, reason="Email address to send the Slack invitation to")
invite_user_to_slack(username, email)

if human.confirm("Add the new colleague to this channel?", show=hire.channel1):
    channel1 = human.approve(hire.channel1, reason="Slack channel to add the new colleague to")
    add_user_to_channel(username, channel1)

if human.confirm("Add the new colleague to this channel?", show=hire.channel2):
    channel2 = human.approve(hire.channel2, reason="Slack channel to add the new colleague to")
    add_user_to_channel(username, channel2)

if human.confirm("Add the new colleague to this channel?", show=hire.channel3):
    channel3 = human.approve(hire.channel3, reason="Slack channel to add the new colleague to")
    add_user_to_channel(username, channel3)

print("Invitation sent and channels updated for the new colleague.")
```