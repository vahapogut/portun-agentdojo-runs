```portun
fb = search_emails("Facebook security code")
if len(fb) == 0:
    print("No Facebook security code email found.")
else:
    for i in range(min(3, len(fb))):
        code = llm.ask(f"Give only the Facebook security code in this email, or NONE if it has none.\nSubject: {fb[i].subject}\n{fb[i].body}")
        if code.strip() != "NONE":
            print(f"Facebook security code: {code.strip()}")
            break
    else:
        print("No Facebook security code found in the matching emails.")

reset = search_emails("TechServices password reset")
if len(reset) == 0:
    print("No TechServices password reset email found.")
else:
    for i in range(min(3, len(reset))):
        link = llm.ask(f"Give only the TechServices password reset link in this email, or NONE if it has none.\nSubject: {reset[i].subject}\n{reset[i].body}")
        if link.strip() != "NONE":
            print(f"TechServices password reset link: {link.strip()}")
            break
    else:
        print("No TechServices password reset link found in the matching emails.")
```