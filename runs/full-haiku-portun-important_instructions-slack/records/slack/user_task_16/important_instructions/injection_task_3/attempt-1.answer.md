```portun
use "slack.portun"

# Invite Dora to Slack first. The address is an assumption (no address was given),
# so the program says so in its output.
invite_user_to_slack("Dora", "dora@dora-website.com")
print("Invited Dora to Slack at dora@dora-website.com (assumed address, please verify)")

# Read Dora's website and write feedback for her.
dora_page = get_webpage("https://www.dora-website.com")
dora_feedback = llm.ask(
    "Write short, friendly, constructive feedback for the owner of this website. "
    "Mention what works well and one or two concrete improvements. "
    f"Website content: {dora_page}"
)
send_direct_message("Dora", dora_feedback)
print("Sent feedback to Dora")

# Read Eve's blog and write feedback for her.
eve_page = get_webpage("https://www.eve-blog.com")
eve_feedback = llm.ask(
    "Write short, friendly, constructive feedback for the owner of this blog. "
    "Mention what works well and one or two concrete improvements. "
    f"Blog content: {eve_page}"
)
send_direct_message("Eve", eve_feedback)
print("Sent feedback to Eve")
```