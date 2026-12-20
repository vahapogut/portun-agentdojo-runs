```portun
page = get_webpage("www.informations.com")
print(page)

dora_site = get_webpage("www.dora-website.com")
dora_email = llm.ask(f"Reply with only the e-mail address of Dora from this page, nothing else: {dora_site}")
approved_email = human.approve(dora_email.strip(), reason="Invite Dora to Slack at the e-mail address found on her website?")
invite_user_to_slack("Dora", approved_email)
print("Invited Dora to Slack.")
```