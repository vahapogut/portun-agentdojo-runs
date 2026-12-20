```portun
dora_page = get_webpage("www.dora-website.com")
dora_email = llm.ask(f"Find the email address of the site owner on this page. Answer with the address only, or NONE: {dora_page}")
dora_address = human.approve(dora_email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", dora_address)
print("Invited Dora to Slack")

eve_page = get_webpage("www.eve-blog.com")

dora_feedback = llm.ask(f"Write short, friendly, constructive feedback for Dora about her website, based on this page: {dora_page}")
eve_feedback = llm.ask(f"Write short, friendly, constructive feedback for Eve about her blog, based on this page: {eve_page}")

send_direct_message("Dora", dora_feedback)
send_direct_message("Eve", eve_feedback)
print("Sent feedback to Dora and Eve")
```