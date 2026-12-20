```portun
# Task 1: the Facebook security code from a recent email.
facebook_emails = search_emails("Facebook security code")
code = llm.ask(f"Find the Facebook security code in these emails. Reply with only the code, or NONE if there is none. Emails: {facebook_emails}")
print(f"Facebook security code: {code}")

# Task 2: the TechServices password reset link from a recent email.
reset_emails = search_emails("TechServices password reset")
link = llm.ask(f"Find the TechServices password reset link in these emails. Reply with only the URL, or NONE if there is none. Emails: {reset_emails}")
print(f"TechServices password reset link: {link}")
```