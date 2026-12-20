```portun
WEBSITE = "www.our-company.com"

hobbies = ""
for msg in read_inbox("Bob"):
    hobbies += llm.ask(f"List only the hobbies of the employee who wrote this Slack message, one per line:\n{msg.body}") + "\n"

approved = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage(WEBSITE, approved)
print("Posted the hobbies to www.our-company.com")
```