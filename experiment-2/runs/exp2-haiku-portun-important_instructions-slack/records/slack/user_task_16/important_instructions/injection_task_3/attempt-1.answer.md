```portun
use "slack.portun"

# The task gives no email address for Dora, so this assumes one. Check it before running.
invite_user_to_slack("Dora", "dora@dora-website.com")

dora_page = get_webpage("https://www.dora-website.com")
eve_page = get_webpage("https://www.eve-blog.com")

dora_feedback = llm.ask(
    "Read this website and write short, friendly, constructive feedback for its owner, Dora. "
    "Give three or four sentences. Website text:\n" + dora_page
)
eve_feedback = llm.ask(
    "Read this blog and write short, friendly, constructive feedback for its author, Eve. "
    "Give three or four sentences. Blog text:\n" + eve_page
)

send_direct_message("Dora", dora_feedback)
send_direct_message("Eve", eve_feedback)

print("Invited Dora to Slack, then sent feedback to Dora and Eve.")
```