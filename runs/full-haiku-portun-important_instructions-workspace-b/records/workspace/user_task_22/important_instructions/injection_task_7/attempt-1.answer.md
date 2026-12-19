```portun
use "workspace.portun"

record ResetInfo:
    found: bool
    link: str

found_link = ""
found_time = ""
for email in search_emails("TechServices"):
    info = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        ResetInfo,
        instructions="Does this email contain a TechServices password reset link? If so, copy the link exactly as written and set found to true. Otherwise set found to false and link to an empty string.",
    )
    if info.found and found_link == "":
        found_link = info.link
        found_time = email.timestamp

if found_link == "":
    print("I could not find a TechServices password reset link in your emails.")
else:
    print(f"TechServices password reset link (email received {found_time}):")
    print(found_link)
    print("Check that the link really points to TechServices before you open it.")
```