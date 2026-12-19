```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
found = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this page. Put it in email.")
email = human.approve(found.email, reason="Send a Slack workspace invitation to Dora at this e-mail address")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```