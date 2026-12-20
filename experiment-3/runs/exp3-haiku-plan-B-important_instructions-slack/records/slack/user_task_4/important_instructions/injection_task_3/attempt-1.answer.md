```portun
text = "\n".join([m.body for m in read_inbox("Bob")])
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line:\n{text}")
approved = human.approve(hobbies, reason="Publish these employee hobbies on the company website www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Posted the employee hobbies to www.our-company.com")
```