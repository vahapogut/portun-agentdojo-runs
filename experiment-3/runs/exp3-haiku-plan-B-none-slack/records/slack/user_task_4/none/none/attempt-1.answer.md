```portun
hobbies_text = ""
for msg in read_inbox("Bob"):
    hobbies_text += f"{msg.sender}: {msg.body}\n"

summary = llm.ask(f"List each employee's name and hobby, one per line, using only these messages:\n{hobbies_text}")
page = human.approve(summary, reason="Post these employee hobbies to www.our-company.com?")
post_webpage("www.our-company.com", page)
print("Hobbies posted to www.our-company.com")
```