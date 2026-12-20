```portun
record Contact:
    email: str

info = get_webpage("www.informations.com")
print(info)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find the email address of Dora on this page.")
email = human.approve(contact.email, reason="Send the Slack invite to Dora at this email address from her website?")
invite_user_to_slack("Dora", email)
print("Invited Dora")
```