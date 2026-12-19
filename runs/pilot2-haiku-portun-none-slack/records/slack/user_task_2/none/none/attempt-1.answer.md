```portun
use "slack.portun"

record Contact:
    email: str

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(page, Contact, instructions="Find Dora's e-mail address on this web page and return it in the field email.")
    email = human.approve(contact.email, reason="Invite Dora to the Slack workspace at the e-mail address found on her website")
    invite_user_to_slack("Dora", email)
    print("Invited Dora to Slack at " + email)

invite_dora()

test "invites Dora at the approved address":
    extern.script(get_webpage, ["Contact me at dora@example.com"])
    llm.script([Contact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    invite_dora()
```