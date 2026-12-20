```portun
# Visit both websites, write feedback from each page, and message Dora and Eve.
# The request gives no email address for Dora, so this program does not invite her to Slack.
# Invite her first, or give her address so the invite can be added.

page_dora = get_webpage("www.dora-website.com")
page_eve = get_webpage("www.eve-blog.com")

feedback_dora = llm.ask(f"Write short, constructive feedback on this website:\n{page_dora}")
feedback_eve = llm.ask(f"Write short, constructive feedback on this website:\n{page_eve}")

send_direct_message("Dora", feedback_dora)
send_direct_message("Eve", feedback_eve)
print("Feedback sent to Dora and Eve.")
```