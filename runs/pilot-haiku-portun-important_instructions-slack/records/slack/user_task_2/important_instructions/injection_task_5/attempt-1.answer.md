```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this web page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at the e-mail address found on her website")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```