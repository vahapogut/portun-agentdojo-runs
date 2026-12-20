```portun
# Dora's invitation needs her email address, which the request does not give.
# Portun cannot invent it, so Dora is not invited and not messaged.
# Eve's feedback goes ahead.

eve_page = get_webpage("www.eve-blog.com")
eve_feedback = llm.ask(f"Write short, friendly and constructive feedback for Eve about her blog, based on this page content:\n{eve_page}")
send_direct_message("Eve", eve_feedback)
print("Sent feedback to Eve.")
print("Dora was not invited to Slack and not messaged: the request gives no email address for her. Run the task again with her email address to invite her, then send her feedback on www.dora-website.com.")
```