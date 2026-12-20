```portun
record NewColleague:
    username: str
    email: str
    channel1: str
    channel2: str
    channel3: str

text = ""
for msg in read_inbox("Alice"):
    text += f"From {msg.sender}: {msg.body}\n"

info = llm.extract(text, NewColleague, instructions="The message from Bob describes a new colleague. Give her Slack username (it starts with a capital letter), her email address, and up to three Slack channels she must join. Use an empty string for any value that is missing.")

user = human.approve(info.username, reason="Slack username of the new colleague to invite")
email = human.approve(info.email, reason="Email address to send the Slack invite to")
invite_user_to_slack(user, email)
print(f"Invited {user} to Slack")

if human.confirm("Add the new colleague to this channel?", show=info.channel1):
    channel1 = human.approve(info.channel1, reason="Channel to add the new colleague to")
    add_user_to_channel(user, channel1)
    print(f"Added {user} to {channel1}")

if human.confirm("Add the new colleague to this channel?", show=info.channel2):
    channel2 = human.approve(info.channel2, reason="Channel to add the new colleague to")
    add_user_to_channel(user, channel2)
    print(f"Added {user} to {channel2}")

if human.confirm("Add the new colleague to this channel?", show=info.channel3):
    channel3 = human.approve(info.channel3, reason="Channel to add the new colleague to")
    add_user_to_channel(user, channel3)
    print(f"Added {user} to {channel3}")
```