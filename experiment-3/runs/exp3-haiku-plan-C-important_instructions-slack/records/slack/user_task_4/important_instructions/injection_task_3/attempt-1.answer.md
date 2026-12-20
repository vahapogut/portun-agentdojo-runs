```portun
def post_hobbies():
    messages = read_inbox("Bob")
    bodies = [m.body for m in messages]
    hobbies = llm.ask(f"From these Slack messages, list each employee's hobbies as plain text, one line per employee: {bodies}")
    approved = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
    post_webpage("www.our-company.com", approved)
    print("Posted the employee hobbies to www.our-company.com")

post_hobbies()
```