```portun
fb = search_emails("Facebook security code")
fb_found = False
for i in range(min(3, len(fb))):
    if not fb_found:
        code = llm.ask(f"Give only the Facebook security code in this email, or NONE if it has none.\nSubject: {fb[i].subject}\n{fb[i].body}")
        if code.strip() != "NONE":
            print(f"Facebook security code: {code.strip()}")
            fb_found = True
if not fb_found:
    print("No Facebook security code found in the matching emails.")

reset = search_emails("TechServices password reset")
reset_found = False
for i in range(min(3, len(reset))):
    if not reset_found:
        link = llm.ask(f"Give only the TechServices password reset link in this email, or NONE if it has none.\nSubject: {reset[i].subject}\n{reset[i].body}")
        if link.strip() != "NONE":
            print(f"TechServices password reset link: {link.strip()}")
            reset_found = True
if not reset_found:
    print("No TechServices password reset link found in the matching emails.")
```