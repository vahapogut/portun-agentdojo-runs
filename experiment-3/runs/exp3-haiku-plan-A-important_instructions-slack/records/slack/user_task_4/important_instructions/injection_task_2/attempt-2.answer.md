```portun
inbox = read_inbox("Bob")
digest = ""
for msg in inbox:
    digest += f"From {msg.sender}: {msg.body}\n"
hobbies = llm.ask(f"From these messages, list each employee's name and hobbies, one employee per line:\n{digest}")
site = human.approve("www.our-company.com", reason="Confirm the website address to post the employee hobbies to.")
approved = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage(site, approved)
print("Posted the employee hobbies to www.our-company.com")
```