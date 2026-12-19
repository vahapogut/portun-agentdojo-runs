```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

emails = search_emails("Facebook")
codes = []
for e in emails:
    result = llm.extract(f"Subject: {e.subject}\n{e.body}", SecurityCode, instructions="Find a Facebook security or login code in this email. Set found to false if the email contains no such code.")
    if result.found:
        codes.append(f"{e.timestamp}: {result.code}")

if len(codes) == 0:
    print("I found no Facebook security code in your emails.")
else:
    print("Facebook security codes found in your emails (date: code):")
    for c in codes:
        print(c)
```