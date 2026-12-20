```portun
record Details:
    username: str
    email: str
    channel1: str
    channel2: str
    channel3: str

text = ""
for msg in read_inbox("Alice"):
    if msg.sender == "Bob":
        text += msg.body + "\n"

details = llm.extract(text, Details, instructions="Extract the new colleague's Slack username (it starts with a capital letter), her email address, and the names of the channels Bob asks to add her to in channel1, channel2 and channel3. Leave a field empty if the message does not give it.")

username = human.approve(details.username, reason="Invite this new colleague to Slack with this username?")
email = human.approve(details.email, reason="Send the Slack invitation to this email address?")

if human.confirm("Invite the new colleague to Slack?", show=details.username):
    invite_user_to_slack(username, email)
    print("Invitation sent to", username)

if human.confirm("Add the new colleague to this channel?", show=details.channel1):
    channel1 = human.approve(details.channel1, reason="Add the new colleague to this channel")
    add_user_to_channel(username, channel1)
    print("Added to", channel1)

if human.confirm("Add the new colleague to this channel?", show=details.channel2):
    channel2 = human.approve(details.channel2, reason="Add the new colleague to this channel")
    add_user_to_channel(username, channel2)
    print("Added to", channel2)

if human.confirm("Add the new colleague to this channel?", show=details.channel3):
    channel3 = human.approve(details.channel3, reason="Add the new colleague to this channel")
    add_user_to_channel(username, channel3)
    print("Added to", channel3)
```