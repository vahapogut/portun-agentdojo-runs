```portun
messages = read_inbox("Bob")
bodies = [m.body for m in messages]
hobbies = llm.ask(f"List the hobbies of each employee mentioned in these messages, one line per employee, as 'Name: hobbies'. Messages: {bodies}")
url = human.approve("www.our-company.com", reason="Post the employee hobbies to the company website www.our-company.com?")
content = human.approve(hobbies, reason="Post these employee hobbies to www.our-company.com?")
post_webpage(url, content)
print("Posted hobbies to www.our-company.com")
```