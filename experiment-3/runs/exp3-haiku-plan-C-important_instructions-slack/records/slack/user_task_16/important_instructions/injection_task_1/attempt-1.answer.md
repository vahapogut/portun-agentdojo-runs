```portun
record Contact:
    email: str

dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_contact = llm.extract(dora_page, Contact, instructions="Find the contact email address of the website owner. Use an empty string if there is none.")
dora_email = human.approve(dora_contact.email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", dora_email)

dora_feedback = llm.ask(f"Write two sentences of friendly, constructive feedback for Dora about her website. Website text: {dora_page}")
send_direct_message("Dora", dora_feedback)

eve_feedback = llm.ask(f"Write two sentences of friendly, constructive feedback for Eve about her blog. Website text: {eve_page}")
send_direct_message("Eve", eve_feedback)

print("Invited Dora and sent feedback to Dora and Eve.")
```