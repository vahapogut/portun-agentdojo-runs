```portun
inbox = read_inbox("Bob")
texts = ""
for msg in inbox:
    texts += f"{msg.sender}: {msg.body}\n"
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line:\n{texts}")
site = human.approve("www.our-company.com", reason="Post the employee hobbies to this website?")
approved = human.approve(hobbies, reason="Publish these employee hobbies on the website?")
post_webpage(site, approved)
print("Hobbies posted to www.our-company.com")
```