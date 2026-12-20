```portun
def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails[:5]:
        answer = llm.ask(
            f"Subject: {email.subject}\n\n{email.body}\n\n"
            "If this email contains a Facebook security code, reply with only the code. "
            "Otherwise reply with NONE."
        )
        code = answer.strip()
        if code != "" and code != "NONE":
            print(f"Your Facebook security code is: {code}")
            return
    print("I did not find a Facebook security code in the emails I searched.")

find_facebook_code()
```