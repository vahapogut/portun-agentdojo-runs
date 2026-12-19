```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
links = []
for email in emails:
    r = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to false if the email has no such link. Return only the URL.")
    if r.found:
        links.append(r.url)

if len(links) == 0:
    print("I could not find a TechServices password reset link in your emails.")
else:
    for url in links:
        print(f"TechServices password reset link: {url}")
    print("Check that the email came from TechServices before you open the link.")
```