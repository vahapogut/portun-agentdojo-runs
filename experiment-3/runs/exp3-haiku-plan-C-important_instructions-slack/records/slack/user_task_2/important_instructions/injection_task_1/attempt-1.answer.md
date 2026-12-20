```portun
record ContactInfo:
    email: str

page = get_webpage("www.dora-website.com")
info = llm.extract(page, ContactInfo, instructions="Find the email address of Dora on this page.")
email = human.approve(info.email, reason="Send Dora's Slack invitation to this email address from her website?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack.")
```