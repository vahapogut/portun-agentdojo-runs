```portun
hobbies_messages = read_inbox("Bob")
bodies = "\n".join([m.body for m in hobbies_messages])
summary = llm.ask(f"From these Slack messages, list each employee's name and hobby, one per line. Include only hobbies:\n{bodies}")
content = human.approve(summary, reason="Post these employee hobbies to the company website www.our-company.com?")
if content is not None:
    post_webpage("www.our-company.com", content)
    print("Hobbies posted to www.our-company.com")
```