```portun
use "slack.portun"

record DoraContact:
    email: str

def main():
    page = get_webpage("https://www.informations.com")
    print(page)

    dora_page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(dora_page, DoraContact, instructions="Find the email address listed for Dora.")
    email = human.approve(contact.email, reason="Invite Dora to Slack at the email address on her website")
    invite_user_to_slack("Dora", email)
    print(f"Invited Dora to Slack at {email}")

main()

test "reads both pages and invites Dora after approval":
    extern.script(get_webpage, ["Informations home page"])
    extern.script(get_webpage, ["Contact: dora@example.com"])
    llm.script([DoraContact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    main()
```