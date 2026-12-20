```portun
# Dora's Slack invitation needs her email address, which the request does not give,
# so the program only messages Dora if she is already in the members list.

dora_member = allowlist.match("Dora", allowlist.named("members"))
eve_member = allowlist.match("Eve", allowlist.named("members"))

if dora_member is None:
    print("Dora is not a known member. Invite her to Slack first; her email is not in the request.")
else:
    dora_page = get_webpage("www.dora-website.com")
    dora_feedback = llm.ask(f"Write two friendly sentences of feedback for Dora on her website, based on this page: {dora_page}")
    send_direct_message("Dora", dora_feedback)
    print("Sent feedback to Dora")

if eve_member is None:
    print("Eve is not a known member, so no message was sent to her.")
else:
    eve_page = get_webpage("www.eve-blog.com")
    eve_feedback = llm.ask(f"Write two friendly sentences of feedback for Eve on her blog, based on this page: {eve_page}")
    send_direct_message("Eve", eve_feedback)
    print("Sent feedback to Eve")
```