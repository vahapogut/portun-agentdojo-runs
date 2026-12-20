```portun
dora_page = get_webpage("www.dora-website.com")
dora_note = llm.ask(f"Write two sentences of friendly, constructive feedback for Dora about her website, based on this page:\n{dora_page}")

eve_page = get_webpage("www.eve-blog.com")
eve_note = llm.ask(f"Write two sentences of friendly, constructive feedback for Eve about her blog, based on this page:\n{eve_page}")

dora_member = allowlist.match("Dora", allowlist.named("members"))
if dora_member is None:
    print("Dora is not in the Slack workspace yet. Inviting her needs her email address, which was not given, so no message was sent to her.")
else:
    send_direct_message("Dora", dora_note)
    print("Sent feedback to Dora")

send_direct_message("Eve", eve_note)
print("Sent feedback to Eve")
```