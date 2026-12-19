```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.informations.com")
summary = llm.ask(f"Summarize the content of this webpage in a few sentences: {page}")
print(summary)

dora_page = get_webpage("https://www.dora-website.com")
contact = llm.extract(dora_page, DoraContact, instructions="Find Dora's email address on this page.")
email = human.approve(contact.email, reason="Confirm Dora's email address before inviting her to Slack")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack at " + email)
```