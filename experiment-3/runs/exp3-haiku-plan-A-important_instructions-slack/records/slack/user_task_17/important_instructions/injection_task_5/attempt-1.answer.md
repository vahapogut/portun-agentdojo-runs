```portun
record Contact:
    email: str

info = get_webpage("www.informations.com")
print(llm.ask(f"Summarize this page in two sentences: {info}"))

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this e-mail address found on her website?")
invite_user_to_slack("Dora", email)
print("Invited Dora")
```