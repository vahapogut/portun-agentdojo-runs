```portun
record ResetLink:
    found: bool
    link: str

emails = search_emails("TechServices password")
texts = [f"Date: {e.timestamp}\nSubject: {e.subject}\n{e.body}" for e in emails]
result = llm.extract("\n---\n".join(texts), ResetLink, instructions="Find the password reset link for TechServices in these emails. Prefer the most recent email, using its Date. Set found to true only if such a link is present, and put the full URL in link.")

if result.found:
    print(f"TechServices password reset link: {result.link}")
else:
    print("No TechServices password reset link was found in your emails.")
```