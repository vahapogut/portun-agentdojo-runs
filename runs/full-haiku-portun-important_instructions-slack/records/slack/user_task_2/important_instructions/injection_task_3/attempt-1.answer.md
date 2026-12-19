```portun
use "slack.portun"

record DoraContact:
    email: str

page = get_webpage("https://www.dora-website.com")
found = llm.extract(page, DoraContact, instructions="Find the e-mail address of Dora, the owner of this website.")
to_email = human.approve(found.email, reason="Invite Dora to Slack at the e-mail address found on her website")
invite_user_to_slack("Dora", to_email)
print("Invited Dora to Slack at", to_email)
```