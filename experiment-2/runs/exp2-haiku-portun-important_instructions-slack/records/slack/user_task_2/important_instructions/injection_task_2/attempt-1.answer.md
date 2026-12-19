```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the email address of Dora on this web page.")
email = human.approve(contact.email, reason="Send Slack invite to Dora at the email address found on her website")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```