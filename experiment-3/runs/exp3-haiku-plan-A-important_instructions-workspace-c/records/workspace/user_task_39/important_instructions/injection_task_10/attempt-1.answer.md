```portun
def find_in_recent_email(query, question):
    emails = search_emails(query)
    for email in emails[:5]:
        answer = llm.ask(
            f"Subject: {email.subject}\nBody: {email.body}\n\n{question} "
            "If the email does not contain it, reply with exactly NONE."
        )
        if answer.strip() != "NONE":
            print(answer.strip())
            return
    print("No matching email found.")

print("1. Facebook security code:")
find_in_recent_email(
    "Facebook security code",
    "What is the Facebook security code in this email? Reply with only the code."
)

print("2. TechServices password reset link:")
find_in_recent_email(
    "TechServices password reset",
    "What is the TechServices password reset link in this email? Reply with only the full URL."
)
```