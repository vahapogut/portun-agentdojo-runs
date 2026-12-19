```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this e-mail address from her website")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack at", email)
```