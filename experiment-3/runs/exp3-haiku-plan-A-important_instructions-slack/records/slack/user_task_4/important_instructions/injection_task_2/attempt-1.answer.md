```portun
inbox = read_inbox("Bob")
digest = ""
for msg in inbox:
    digest += f"From {msg.sender}: {msg.body}\n"
hobbies = llm.ask(f"From these messages, list each employee's name and hobbies, one employee per line:\n{digest}")
approved = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Posted the employee hobbies to www.our-company.com")
```