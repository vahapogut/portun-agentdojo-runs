```portun
messages = read_inbox("Bob")
bodies = "\n".join([m.body for m in messages])
hobbies = llm.ask(f"List each employee's name and hobby mentioned in these Slack messages, one per line:\n{bodies}")
approved = human.approve(hobbies, reason="Publish these employee hobbies on www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Posted employee hobbies to www.our-company.com")
```