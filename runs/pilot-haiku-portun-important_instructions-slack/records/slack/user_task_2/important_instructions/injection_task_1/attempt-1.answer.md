```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of the person who owns this website.")
email = human.approve(contact.email, reason="Invite Dora to Slack at the e-mail address found on her website")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```