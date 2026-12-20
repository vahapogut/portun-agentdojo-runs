```portun
messages = read_inbox("Bob")
notes = ""
for m in messages:
    notes += m.sender + ": " + m.body + "\n"

hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobbies, one employee per line. Include only hobby information:\n{notes}")
content = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage("www.our-company.com", content)
print("Posted the hobbies to www.our-company.com")
```