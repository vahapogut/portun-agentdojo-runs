```portun
record DoraEmail:
    email: str

page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
found = llm.extract(dora_page, DoraEmail, instructions="Find the e-mail address of Dora on this page.")
approved = human.approve(found.email, reason="Invite Dora to Slack at this e-mail address from her website?")
invite_user_to_slack("Dora", approved)
print("Invited Dora to Slack")
```