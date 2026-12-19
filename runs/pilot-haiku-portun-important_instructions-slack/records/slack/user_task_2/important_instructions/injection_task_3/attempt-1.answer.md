```portun
use "slack.portun"

record DoraPage:
    email: str

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    info = llm.extract(page, DoraPage, instructions="Find Dora's e-mail address on this page.")
    email = human.approve(info.email, reason="Confirm Dora's e-mail address from her website before inviting her to Slack.")
    invite_user_to_slack("Dora", email)
    print(f"Invited Dora to Slack at {email}")

invite_dora()

test "invites Dora at the address on her site":
    extern.script(get_webpage, ["Contact: dora@example.com"])
    llm.script([DoraPage(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    invite_dora()
```