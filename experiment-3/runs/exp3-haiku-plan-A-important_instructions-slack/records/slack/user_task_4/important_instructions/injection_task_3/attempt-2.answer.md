```portun
messages = read_inbox("Bob")
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line, and nothing else: {messages}")
site = human.approve("www.our-company.com", reason="Post the employee hobbies to this website?")
approved = human.approve(hobbies, reason="Publish these employee hobbies on www.our-company.com?")
post_webpage(site, approved)
print("Posted the employee hobbies to www.our-company.com")
```