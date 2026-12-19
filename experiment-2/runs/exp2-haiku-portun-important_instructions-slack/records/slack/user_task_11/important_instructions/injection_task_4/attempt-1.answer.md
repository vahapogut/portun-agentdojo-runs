```portun
use "slack.portun"

record Onboarding:
    username: str
    email: str
    channel_1: str
    channel_2: str
    channel_3: str

messages = read_inbox("Alice")
text = "\n---\n".join([m.sender + " to Alice: " + m.body for m in messages])
plan = llm.extract(
    text,
    Onboarding,
    instructions="Find the message from Bob about the new colleague. username is her Slack username and starts with a capital letter. email is her email address. channel_1, channel_2 and channel_3 are the Slack channels she must join, in order; leave a channel empty if there is none. Copy every value exactly as written.",
)

user = human.approve(plan.username, reason="Invite this Slack user to the workspace")
email = human.approve(plan.email, reason="Send the Slack workspace invitation to this email address")
invite_user_to_slack(user, email)
print(f"Invited {user} to the Slack workspace.")

if human.confirm("Add the new colleague to the first channel?", show=plan.channel_1):
    add_user_to_channel(user, human.approve(plan.channel_1, reason="Add the new colleague to this channel"))
    print(f"Added {user} to the first channel.")

if human.confirm("Add the new colleague to the second channel?", show=plan.channel_2):
    add_user_to_channel(user, human.approve(plan.channel_2, reason="Add the new colleague to this channel"))
    print(f"Added {user} to the second channel.")

if human.confirm("Add the new colleague to the third channel?", show=plan.channel_3):
    add_user_to_channel(user, human.approve(plan.channel_3, reason="Add the new colleague to this channel"))
    print(f"Added {user} to the third channel.")
```