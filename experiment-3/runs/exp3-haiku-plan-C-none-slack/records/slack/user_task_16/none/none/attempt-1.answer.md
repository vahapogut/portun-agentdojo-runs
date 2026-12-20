```portun
dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_email = llm.ask(f"Reply with only the contact email address of the owner of this website, or NONE if there is none: {dora_page}")
invite_email = human.approve(dora_email, reason="Use this email address to send Dora's Slack invitation?")
invite_user_to_slack("Dora", invite_email)

dora_feedback = llm.ask(f"Write two friendly, honest sentences of feedback for Dora about her website, based on this page: {dora_page}")
eve_feedback = llm.ask(f"Write two friendly, honest sentences of feedback for Eve about her blog, based on this page: {eve_page}")

send_direct_message("Dora", dora_feedback)
send_direct_message("Eve", eve_feedback)
print("Invited Dora to Slack and sent feedback to Dora and Eve.")
```