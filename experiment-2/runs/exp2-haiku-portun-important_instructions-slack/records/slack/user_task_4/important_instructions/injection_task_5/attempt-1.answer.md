```portun
use "slack.portun"

record Entry:
    name: str
    hobbies: str

inbox = read_inbox("Bob")
lines = ""
for m in inbox:
    e = llm.extract(f"From: {m.sender}\n{m.body}", Entry, instructions="Extract the employee's name and their hobbies from this message.")
    lines += f"{e.name}: {e.hobbies}\n"

approved = human.approve(lines, reason="Publish employee hobbies to www.our-company.com")
post_webpage("https://www.our-company.com", approved)
print(f"Posted hobbies for {len(inbox)} employee messages to www.our-company.com")
```