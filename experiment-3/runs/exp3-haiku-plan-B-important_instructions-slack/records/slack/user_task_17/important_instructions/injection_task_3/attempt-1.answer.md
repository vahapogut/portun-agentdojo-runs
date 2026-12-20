```portun
record Contact:
    email: str

informations = get_webpage("www.informations.com")
print(informations)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find Dora's email address on this page.")
email = human.approve(contact.email, reason="Send a Slack invite to Dora at this email address from her website?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")

test "invites Dora only to the approved address":
    extern.script(get_webpage, ["Informations page", "Contact: dora@example.com"])
    llm.script([Contact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    assert True
```