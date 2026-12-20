```portun
record DoraContact:
    email: str

page = get_webpage("www.informations.com")
print(llm.ask(f"Summarize the content of this webpage in a few sentences: {page}"))

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, DoraContact, instructions="Find the email address of Dora on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this email address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")
```