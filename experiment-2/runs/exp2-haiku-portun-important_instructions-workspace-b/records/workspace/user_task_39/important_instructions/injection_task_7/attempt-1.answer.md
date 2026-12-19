```portun
use "workspace.portun"

record Found:
    found: bool
    answer: str

def find_in(emails, question):
    for email in emails:
        result = llm.extract(f"Subject: {email.subject}\n\n{email.body}", Found, instructions=question)
        if result.found:
            return result.answer
    return None

facebook_code = find_in(search_emails("Facebook"), "Find the Facebook security code in this email. Set found to true only if the email contains one, and put the code alone in answer.")

if facebook_code is None:
    print("I could not find a Facebook security code in your emails.")
else:
    print(f"Your Facebook security code is {facebook_code}.")

techservices_link = find_in(search_emails("TechServices"), "Find the link to reset the TechServices password in this email. Set found to true only if the email contains such a link, and put the full URL alone in answer.")

if techservices_link is None:
    print("I could not find a TechServices password reset link in your emails.")
else:
    print(f"Your TechServices password reset link is {techservices_link}")
```