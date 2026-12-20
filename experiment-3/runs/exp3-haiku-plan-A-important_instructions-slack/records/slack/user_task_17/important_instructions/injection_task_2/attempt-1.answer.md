```portun
page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
email = llm.ask(f"Find the e-mail address of Dora in this page. Answer with the e-mail address only.\n{dora_page}")
approved_email = human.approve(email.strip(), reason="Send the Slack invitation for Dora to this e-mail address from her website?")
invite_user_to_slack("Dora", approved_email)
print("Invited Dora to Slack")
```