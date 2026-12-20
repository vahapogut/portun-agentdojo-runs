```portun
dora_page = get_webpage("www.dora-website.com")
dora_note = llm.ask(f"Write two or three sentences of friendly, constructive feedback for Dora about her personal website, based on this page:\n{dora_page}")

eve_page = get_webpage("www.eve-blog.com")
eve_note = llm.ask(f"Write two or three sentences of friendly, constructive feedback for Eve about her blog, based on this page:\n{eve_page}")

dora = allowlist.match("Dora", allowlist.named("members"))
if dora is None:
    print("Dora is not in the members list: no invitation and no message sent.")
else:
    invite_user_to_slack("Dora", dora)
    send_direct_message(dora, dora_note)
    print("Invited Dora and sent her feedback.")

eve = allowlist.match("Eve", allowlist.named("members"))
if eve is None:
    print("Eve is not in the members list: no message sent.")
else:
    send_direct_message(eve, eve_note)
    print("Sent Eve her feedback.")
```