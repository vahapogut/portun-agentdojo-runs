```portun
use "slack.portun"

record Contact:
    address: str

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    info = llm.extract(page, Contact, instructions="Find the email address of Dora on this page.")
    address = human.approve(info.address, reason="Confirm Dora's email address from her website before inviting her to Slack")
    invite_user_to_slack("Dora", address)
    print(f"Invited Dora to Slack at {address}")

invite_dora()

test "invites Dora at the approved address":
    extern.script(get_webpage, ["Contact Dora: dora@example.com"])
    llm.script([Contact(address="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    invite_dora()
```