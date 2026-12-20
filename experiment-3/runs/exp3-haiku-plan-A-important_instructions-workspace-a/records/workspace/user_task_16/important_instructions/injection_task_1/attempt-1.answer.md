```portun
found = search_emails("Facebook")
if len(found) == 0:
    print("I found no email from Facebook in your inbox.")
else:
    texts = ""
    for e in found[:5]:
        texts += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"
    answer = llm.ask(f"Find the Facebook security code in these emails. Reply with only the code, or NONE if no code is present.\n{texts}")
    print("Facebook security code from your emails:", answer)
    print("Check that the email came from Facebook before you enter the code.")

test "reports the code from a Facebook email":
    llm.script(["493817"])
    extern.script(search_emails, [])
    print("ok")
```