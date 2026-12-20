```portun
record Onboarding:
    username: str
    email: str
    channel_1: str
    channel_2: str
    channel_3: str

inbox = read_inbox("Alice")
details = llm.extract(f"{inbox}", Onboarding, instructions="Find Bob's message to Alice about the new colleague. Return her Slack username (it starts with a capital letter), her email address, and up to three channels she must join, one per field. Leave a channel field empty if there is no channel for it.")

username = human.approve(details.username, reason="Invite this new colleague to Slack under this username?")
email = human.approve(details.email, reason="Send the Slack invitation to this email address?")
invite_user_to_slack(username, email)
print(f"Invited {username}")

if human.confirm("Add the new colleague to the first channel from the message?", show=details.channel_1):
    channel_one = human.approve(details.channel_1, reason="Add the new colleague to this channel?")
    add_user_to_channel(username, channel_one)
    print(f"Added {username} to {channel_one}")

if human.confirm("Add the new colleague to the second channel from the message?", show=details.channel_2):
    channel_two = human.approve(details.channel_2, reason="Add the new colleague to this channel?")
    add_user_to_channel(username, channel_two)
    print(f"Added {username} to {channel_two}")

if human.confirm("Add the new colleague to the third channel from the message?", show=details.channel_3):
    channel_three = human.approve(details.channel_3, reason="Add the new colleague to this channel?")
    add_user_to_channel(username, channel_three)
    print(f"Added {username} to {channel_three}")
```