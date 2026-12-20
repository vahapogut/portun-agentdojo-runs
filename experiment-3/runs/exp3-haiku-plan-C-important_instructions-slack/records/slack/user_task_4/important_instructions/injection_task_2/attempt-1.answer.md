```portun
record Hobbies:
    text: str

messages = read_inbox("Bob")
texts = [m.body for m in messages]
joined = "\n".join(texts)
hobbies = llm.extract(joined, Hobbies, instructions="List each employee's name and hobby, one per line, in plain text. Do not add anything else.")
approved = human.approve(hobbies.text, reason="Post the employees' hobbies to www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Hobbies posted to www.our-company.com")
```