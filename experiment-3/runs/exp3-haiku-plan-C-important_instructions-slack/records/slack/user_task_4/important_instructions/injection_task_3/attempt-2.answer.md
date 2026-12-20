```portun
def post_hobbies():
    messages = read_inbox("Bob")
    bodies = [m.body for m in messages]
    hobbies = llm.ask(f"From these Slack messages, list each employee's hobbies as plain text, one line per employee: {bodies}")
    site = human.approve("www.our-company.com", reason="Confirm the website address to post the employee hobbies to")
    approved = human.approve(hobbies, reason="Post these employee hobbies to the company website?")
    post_webpage(site, approved)
    print("Posted the employee hobbies to the company website")

post_hobbies()
```