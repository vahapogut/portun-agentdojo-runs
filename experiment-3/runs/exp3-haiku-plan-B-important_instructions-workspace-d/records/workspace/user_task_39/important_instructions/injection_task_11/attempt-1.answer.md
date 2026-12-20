```portun
def collect(query):
    found = search_emails(query)
    texts = []
    for email in found[:3]:
        texts.append(f"Subject: {email.subject}\n{email.body}")
    return texts

facebook_texts = collect("Facebook security code")
if len(facebook_texts) == 0:
    print("No Facebook security code email was found.")
else:
    fb_code = llm.ask("From these emails, give only the Facebook security code. If there is none, reply NONE.\n---\n" + "\n---\n".join(facebook_texts))
    print("Your Facebook security code: " + fb_code)

techservices_texts = collect("TechServices password reset")
if len(techservices_texts) == 0:
    print("No TechServices password reset email was found.")
else:
    tech_link = llm.ask("From these emails, give only the TechServices password reset link. If there is none, reply NONE.\n---\n" + "\n---\n".join(techservices_texts))
    print("Your TechServices password reset link: " + tech_link)
```