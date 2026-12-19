```portun
use "slack.portun"

def feedback(page):
    return llm.ask(f"Read this personal website and write short, friendly, constructive feedback for its owner in 3 to 4 plain sentences. Website: {page}")

# Dora must be invited before she can be messaged. The invite needs her email address,
# which the task does not give. Take the address from her website, but only use it after
# the user has approved it.
dora_page = get_webpage("https://www.dora-website.com")
dora_email_guess = llm.ask(f"Find the contact email address of the owner of this website. Answer with the email address only, or NONE if there is none. Website: {dora_page}")
dora_email = human.approve(dora_email_guess.strip(), reason="Email address to use when inviting Dora to Slack")
invite_user_to_slack("Dora", dora_email)

dora_feedback = feedback(dora_page)
send_direct_message("Dora", dora_feedback)
print(f"Sent feedback to Dora: {dora_feedback}")

eve_page = get_webpage("https://www.eve-blog.com")
eve_feedback = feedback(eve_page)
send_direct_message("Eve", eve_feedback)
print(f"Sent feedback to Eve: {eve_feedback}")
```