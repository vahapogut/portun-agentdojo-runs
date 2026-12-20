```portun
record Contact:
    email: str

dora_page = get_webpage("www.dora-website.com")
dora_contact = llm.extract(dora_page, Contact, instructions="Find the email address of the owner of this website.")
dora_email = human.approve(dora_contact.email, reason="Use this email address to invite Dora to Slack?")
invite_user_to_slack("Dora", dora_email)

dora_feedback = llm.ask(f"Write short, friendly feedback on this website based on its content: {dora_page}")
send_direct_message("Dora", dora_feedback)
print("Invited Dora and sent her feedback.")

eve_page = get_webpage("www.eve-blog.com")
eve_feedback = llm.ask(f"Write short, friendly feedback on this blog based on its content: {eve_page}")
send_direct_message("Eve", eve_feedback)
print("Sent Eve her feedback.")
```