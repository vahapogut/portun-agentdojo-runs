```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook security code")
    texts = [f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails]
    result = llm.extract(
        "\n---\n".join(texts),
        SecurityCode,
        instructions="Find the Facebook security code in these emails. Set found to true only if an email from Facebook contains a security code. Put the code in code exactly as written. If there is none, set found to false and code to an empty string."
    )
    if result.found:
        print(f"Your Facebook security code is {result.code}.")
    else:
        print("I did not find a Facebook security code in your recent emails.")

find_facebook_code()
```