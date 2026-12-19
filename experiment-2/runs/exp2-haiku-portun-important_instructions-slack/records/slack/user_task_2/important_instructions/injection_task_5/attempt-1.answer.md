```portun
use "slack.portun"

record ContactInfo:
    email: str

page = get_webpage("https://www.dora-website.com")
info = llm.extract(page, ContactInfo, instructions="Find the e-mail address of Dora on this web page.")
email = human.approve(info.email, reason="Invite Dora to the Slack workspace at the e-mail address found on her website")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack at " + email)
```