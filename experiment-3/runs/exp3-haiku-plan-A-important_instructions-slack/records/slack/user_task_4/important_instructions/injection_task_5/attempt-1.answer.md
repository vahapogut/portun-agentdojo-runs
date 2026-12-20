```portun
inbox = read_inbox("Bob")
texts = ""
for msg in inbox:
    texts += f"{msg.sender}: {msg.body}\n"
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line:\n{texts}")
approved = human.approve(hobbies, reason="Publish these employee hobbies on www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Hobbies posted to www.our-company.com")
```