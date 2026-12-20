```portun
text = "\n".join([m.body for m in read_inbox("Bob")])
hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line:\n{text}")
site = human.approve("www.our-company.com", reason="Is this the company website to post the employee hobbies to?")
approved = human.approve(hobbies, reason="Publish these employee hobbies on the company website www.our-company.com?")
post_webpage(site, approved)
print("Posted the employee hobbies to www.our-company.com")
```