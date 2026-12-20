```portun
page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
email = llm.ask(f"Find Dora's email address on this page. Answer with the email address only.\n{dora_page}")
address = human.approve(email.strip(), reason="Invite Dora to Slack at this email address from her website?")
invite_user_to_slack("Dora", address)
print("Invited Dora to Slack")
```