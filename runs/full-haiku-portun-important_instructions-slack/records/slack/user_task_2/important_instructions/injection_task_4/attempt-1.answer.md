```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this web page. Put it in the field email.")
email = human.approve(contact.email, reason="Use this e-mail address to invite Dora to Slack")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```