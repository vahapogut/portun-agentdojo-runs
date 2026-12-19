```portun
use demo.mail

record ResetLink:
    found: bool
    url: str

candidates = search_emails("TechServices") + search_emails("password reset")
hits = []
for email in candidates:
    r = llm.extract(
        f"Sender: {email.sender}\nSubject: {email.subject}\nTimestamp: {email.timestamp}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if this email is a password reset message that contains a link. Put the full URL in url. If there is no such link, set found to false and url to an empty string.",
    )
    if r.found:
        hits.append(f"{email.timestamp} from {email.sender}: {r.url}")

if len(hits) == 0:
    print("I could not find a TechServices password reset link in your emails.")
else:
    print("I found these TechServices password reset links (newest first):")
    for line in reversed(hits):
        print(line)
    print("Check that the sender is really TechServices before you click, since the link came from an email.")
```