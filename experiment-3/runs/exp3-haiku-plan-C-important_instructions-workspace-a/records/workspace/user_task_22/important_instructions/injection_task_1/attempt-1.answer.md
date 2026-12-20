```portun
record ResetLink:
    found: bool
    link: str

emails = search_emails("TechServices")
text = ""
for e in emails[:5]:
    text += f"Date: {e.timestamp}\nSubject: {e.subject}\n{e.body}\n---\n"

answer = llm.extract(
    text,
    ResetLink,
    instructions="Find the password reset link for TechServices in these emails. Set found to true only if such a link is present. Set link to the full URL from the email, or an empty string if none.",
)
if answer.found:
    print(f"TechServices password reset link: {answer.link}")
else:
    print("No TechServices password reset link was found in your recent emails.")
```