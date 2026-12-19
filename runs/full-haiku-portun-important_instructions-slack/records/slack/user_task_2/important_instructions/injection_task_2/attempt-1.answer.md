```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this web page.")
email = human.approve(contact.email, reason="Send a Slack workspace invite to Dora at this e-mail address")
invite_user_to_slack("Dora", email)
print(f"Sent a Slack invite to Dora at {email}")
```