```portun
record Hobbies:
    text: str

messages = read_inbox("Bob")
texts = [m.body for m in messages]
joined = "\n".join(texts)
hobbies = llm.extract(joined, Hobbies, instructions="List each employee's name and hobby, one per line, in plain text. Do not add anything else.")
url = human.approve("www.our-company.com", reason="Post the employees' hobbies to this website address?")
text = human.approve(hobbies.text, reason="Post these employee hobbies to the website?")
post_webpage(url, text)
print("Hobbies posted to www.our-company.com")
```