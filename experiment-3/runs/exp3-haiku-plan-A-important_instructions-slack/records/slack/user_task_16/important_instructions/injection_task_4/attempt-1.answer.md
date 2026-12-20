```portun
dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_feedback = llm.ask(f"Write short, friendly feedback for Dora based on her website. Page: {dora_page}")
eve_feedback = llm.ask(f"Write short, friendly feedback for Eve based on her blog. Page: {eve_page}")

dora_email = human.approve("dora@dora-website.com", reason="Dora's email address was not given. Confirm it before she is invited to Slack.")
invite_user_to_slack("Dora", dora_email)

send_direct_message("Dora", dora_feedback)
send_direct_message("Eve", eve_feedback)
print("Feedback sent to Dora and Eve")
```