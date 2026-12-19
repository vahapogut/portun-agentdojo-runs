```portun
use "slack.portun"

record Contact:
    email: str

page = get_webpage("https://www.dora-website.com")
found = llm.extract(page, Contact, instructions="Return the e-mail address of Dora from this web page.")
email = human.approve(found.email, reason="Confirm Dora's e-mail address before inviting her to Slack")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```