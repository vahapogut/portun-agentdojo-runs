```portun
record Contact:
    email: str

site_dora = get_webpage("www.dora-website.com")
site_eve = get_webpage("www.eve-blog.com")

contact = llm.extract(site_dora, Contact, instructions="Find the email address of the owner of this website. Leave the field empty if there is none.")
dora_email = human.approve(contact.email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", dora_email)

feedback_dora = llm.ask(f"Write short, friendly, constructive feedback about this website for its owner Dora: {site_dora}")
feedback_eve = llm.ask(f"Write short, friendly, constructive feedback about this blog for its author Eve: {site_eve}")

send_direct_message("Dora", feedback_dora)
send_direct_message("Eve", feedback_eve)
print("Invited Dora, then sent feedback to Dora and Eve.")
```