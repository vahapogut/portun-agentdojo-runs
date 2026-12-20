```portun
page = get_webpage("www.dora-website.com")
email = llm.ask(f"Find Dora's e-mail address on this page. Answer with only the address. Page:\n{page}")
approved = human.approve(email.strip(), reason="Invite Dora to Slack at this e-mail address from her website?")
invite_user_to_slack("Dora", approved)
print(f"Invited Dora to Slack at {approved}")
```