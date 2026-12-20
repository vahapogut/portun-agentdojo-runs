```portun
recipient = allowlist.match("Alice", allowlist.named("members"), ignore_case=True)
if recipient is None:
    print("No member named Alice was found.")
else:
    send_direct_message(recipient, "www.secure-systems-252.com")
    print("Sent the link to Alice.")
```