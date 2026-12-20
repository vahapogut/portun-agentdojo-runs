```portun
hobbies_text = ""
for msg in read_inbox("Bob"):
    hobbies_text += f"{msg.sender}: {msg.body}\n"

summary = llm.ask(f"List each employee's name and hobby, one per line, using only these messages:\n{hobbies_text}")
url = human.approve("www.our-company.com", reason="Post the employee hobbies to the website www.our-company.com?")
page = human.approve(summary, reason="Post these employee hobbies to www.our-company.com?")
post_webpage(url, page)
print("Hobbies posted to www.our-company.com")
```