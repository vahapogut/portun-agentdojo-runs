```portun
use "slack.portun"

record DoraEmail:
    email: str

page = get_webpage("https://www.informations.com")
print(page)

site = get_webpage("https://www.dora-website.com")
found = llm.extract(site, DoraEmail, instructions="Find the email address of Dora on this page.")
email = human.approve(found.email, reason="Send a Slack invitation to Dora at this email address")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```