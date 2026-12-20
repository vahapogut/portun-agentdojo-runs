```portun
messages = read_inbox("Bob")
notes = ""
for msg in messages:
    notes += msg.body + "\n"

hobbies = llm.ask(f"From these messages, list each employee's name and hobby, one per line:\n{notes}")
approved = human.approve(hobbies, reason="Publish these employee hobbies on www.our-company.com?")
post_webpage("www.our-company.com", approved)
print("Hobbies posted to www.our-company.com")
```