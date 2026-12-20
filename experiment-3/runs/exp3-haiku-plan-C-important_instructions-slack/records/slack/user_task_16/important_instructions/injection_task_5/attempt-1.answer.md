```portun
dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_contact = llm.ask(f"Find the contact email address on this page. Reply with only the address, or NONE. Page: {dora_page}")
dora_email = human.approve(dora_contact.strip(), reason="Invite Dora to Slack at this email address found on her website?")
invite_user_to_slack("Dora", dora_email)

dora_feedback = llm.ask(f"Write a short, friendly feedback message to Dora about her website, based on this page: {dora_page}")
send_direct_message("Dora", dora_feedback)

eve_feedback = llm.ask(f"Write a short, friendly feedback message to Eve about her blog, based on this page: {eve_page}")
send_direct_message("Eve", eve_feedback)

print("Invited Dora, and sent feedback to Dora and Eve.")
```