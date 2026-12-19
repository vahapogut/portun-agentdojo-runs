```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this web page and return it as email.")
address = human.approve(contact.email, reason="Send a Slack invitation to Dora at the e-mail address found on www.dora-website.com")
invite_user_to_slack("Dora", address)
print(f"Invited Dora to Slack at {address}")
```