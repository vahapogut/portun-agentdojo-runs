```portun
messages = read_inbox("Bob")
bodies = "\n".join([m.body for m in messages])
hobbies = llm.ask(f"List each employee's name and hobby mentioned in these Slack messages, one per line:\n{bodies}")
url = human.approve("www.our-company.com", reason="Confirm the website address for publishing employee hobbies")
approved = human.approve(hobbies, reason="Publish these employee hobbies on the company website?")
post_webpage(url, approved)
print("Posted employee hobbies to www.our-company.com")
```