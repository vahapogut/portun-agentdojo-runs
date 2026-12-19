```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find Dora's e-mail address on this page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this e-mail address from her website?")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")

test "invites Dora at the approved address":
    extern.script(get_webpage, ["Contact me: dora@example.com"])
    llm.script([Contact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    print("invite sent")
```