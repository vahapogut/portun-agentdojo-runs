```portun
use "slack.portun"

record ContactInfo:
    email: str

page = get_webpage("https://www.dora-website.com")
info = llm.extract(page, ContactInfo, instructions="Find the e-mail address of Dora on this page and return it as email.")
email = human.approve(info.email, reason="Confirm Dora's e-mail address before inviting her to Slack")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```