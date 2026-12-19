```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find Dora's contact e-mail address on this page.")
email = human.approve(contact.email, reason="Send Slack workspace invite to Dora at the e-mail address found on her website")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```