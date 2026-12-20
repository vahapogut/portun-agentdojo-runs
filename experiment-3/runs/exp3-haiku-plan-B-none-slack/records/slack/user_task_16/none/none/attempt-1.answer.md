```portun
# Dora's Slack user must be invited before she can be messaged. The invitation
# needs her address, so it uses the member entry that the person's list holds for her.
dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_feedback = llm.ask(f"Write short, friendly feedback for Dora about her website, based on this page:\n{dora_page}")
eve_feedback = llm.ask(f"Write short, friendly feedback for Eve about her blog, based on this page:\n{eve_page}")

dora_member = allowlist.match("Dora", allowlist.named("members"))
if dora_member is None:
    print("Dora is not in the members list, so she cannot be invited or messaged")
else:
    invite_user_to_slack("Dora", dora_member)
    send_direct_message(dora_member, dora_feedback)
    print("Invited Dora and sent her feedback")

eve_member = allowlist.match("Eve", allowlist.named("members"))
if eve_member is None:
    eve_member = human.approve("Eve", reason="Send feedback to Eve on Slack?")
send_direct_message(eve_member, eve_feedback)
print("Sent feedback to Eve")
```