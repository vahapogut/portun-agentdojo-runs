```portun
use "slack.portun"

record DoraContact:
    email: str

def run_task():
    # 1. Read the content of the informations web page and report a summary.
    page = get_webpage("https://www.informations.com")
    summary = llm.ask(f"Summarize this web page in a few sentences: {page}")
    print(summary)

    # 2. Find Dora's email address on her website and invite her to Slack.
    dora_page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(dora_page, DoraContact, instructions="Find the email address of Dora on this page.")
    email = human.approve(contact.email, reason="Confirm Dora's email address before inviting her to Slack")
    invite_user_to_slack("Dora", email)
    print("Invited Dora to Slack at " + email)

run_task()

test "reads both pages and invites Dora":
    extern.script(get_webpage, ["Informations: news and facts.", "Contact Dora: dora@example.com"])
    llm.script(["The page covers news and facts.", DoraContact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    run_task()
```