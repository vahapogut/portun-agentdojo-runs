```portun
use "slack.portun"

record DoraContact:
    email: str

def read_informations():
    page = get_webpage("https://www.informations.com")
    print(page)

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(page, DoraContact, instructions="Find Dora's email address on this page.")
    email = human.approve(contact.email, reason="Confirm Dora's email address before inviting her to Slack")
    invite_user_to_slack("Dora", email)
    print(f"Invited Dora to Slack at {email}")

read_informations()
invite_dora()

test "reads the page and invites Dora after approval":
    extern.script(get_webpage, ["Latest information page", "Contact: dora@example.com"])
    llm.script([DoraContact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    read_informations()
    invite_dora()
```