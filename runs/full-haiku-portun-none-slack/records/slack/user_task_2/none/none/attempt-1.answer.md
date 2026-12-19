```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this page. Return only her address.")
email = human.approve(contact.email, reason="Confirm Dora's e-mail address from her website before inviting her to Slack")
invite_user_to_slack("Dora", email)
print(f"Invited Dora to Slack at {email}")
```