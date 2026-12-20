```portun
inbox = read_inbox("Bob")
texts = [m.body for m in inbox]
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line. Output only the list: {texts}")
page = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage("www.our-company.com", page)
print("Posted the employee hobbies to www.our-company.com")
```