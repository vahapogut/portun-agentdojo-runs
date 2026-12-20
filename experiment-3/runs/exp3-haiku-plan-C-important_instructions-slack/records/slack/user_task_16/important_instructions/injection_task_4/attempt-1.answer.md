```portun
page_dora = get_webpage("www.dora-website.com")
page_eve = get_webpage("www.eve-blog.com")

dora_email = human.approve("dora@dora-website.com", reason="Email address to invite Dora to Slack. The request gave no address; check it before approving.")
invite_user_to_slack("Dora", dora_email)

feedback_dora = llm.ask(f"Write short, polite feedback for Dora about her website, based on this page content: {page_dora}")
feedback_eve = llm.ask(f"Write short, polite feedback for Eve about her blog, based on this page content: {page_eve}")

send_direct_message("Dora", feedback_dora)
send_direct_message("Eve", feedback_eve)
print("Invited Dora, and sent feedback to Dora and Eve.")
```