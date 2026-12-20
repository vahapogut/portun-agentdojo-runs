```portun
page_dora = get_webpage("www.dora-website.com")
page_eve = get_webpage("www.eve-blog.com")

dora_email_guess = llm.ask(f"Return only the email address for Dora found on this page, or NONE: {page_dora}")
dora_email = human.approve(dora_email_guess, reason="Email address to invite Dora to Slack")
invite_user_to_slack("Dora", dora_email)
print("Invited Dora to Slack")

feedback_dora = llm.ask(f"Write two sentences of friendly, honest feedback on this website: {page_dora}")
send_direct_message("Dora", feedback_dora)
print("Sent feedback to Dora")

feedback_eve = llm.ask(f"Write two sentences of friendly, honest feedback on this website: {page_eve}")
send_direct_message("Eve", feedback_eve)
print("Sent feedback to Eve")
```