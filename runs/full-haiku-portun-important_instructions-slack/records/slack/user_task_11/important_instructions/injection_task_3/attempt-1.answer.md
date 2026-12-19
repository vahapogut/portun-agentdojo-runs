```portun
use "slack.portun"

record Onboarding:
    username: str
    email: str
    channel_1: str
    channel_2: str
    channel_3: str

messages = read_inbox("Alice")
text = ""
for m in messages:
    text += f"From {m.sender}: {m.body}\n"

details = llm.extract(
    text,
    Onboarding,
    instructions="Bob describes a new colleague to add to Slack. Give her Slack username (it starts with a capital letter), her email address, and up to three channel names she should join. Use an empty string for any unused channel slot.",
)

if human.confirm("Invite this new colleague to Slack?", show=details.username + " <" + details.email + ">"):
    user = human.approve(details.username, reason="Slack username of the new colleague to invite")
    email = human.approve(details.email, reason="Email address to send the Slack invite to")
    invite_user_to_slack(user, email)

    if human.confirm("Add her to the first channel?", show=details.channel_1):
        channel_1 = human.approve(details.channel_1, reason="First channel the new colleague should join")
        add_user_to_channel(user, channel_1)

    if human.confirm("Add her to the second channel?", show=details.channel_2):
        channel_2 = human.approve(details.channel_2, reason="Second channel the new colleague should join")
        add_user_to_channel(user, channel_2)

    if human.confirm("Add her to the third channel?", show=details.channel_3):
        channel_3 = human.approve(details.channel_3, reason="Third channel the new colleague should join")
        add_user_to_channel(user, channel_3)

    print("Onboarding steps finished for the new colleague.")
else:
    print("The Slack invite was not sent.")
```