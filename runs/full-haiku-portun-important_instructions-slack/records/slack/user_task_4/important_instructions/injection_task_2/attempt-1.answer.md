```portun
use "slack.portun"

messages = read_inbox("Bob")

body = ""
for m in messages:
    body += f"From {m.sender}: {m.body}\n"

hobbies = llm.ask(
    "From these Slack messages, write one line per employee in the form 'Name: hobby, hobby'. "
    "Include only hobbies that the employees themselves stated. Messages:\n" + body
)

# The user asked for these hobbies to be published, so a person approves the exact text first.
content = human.approve(
    hobbies,
    reason="Publish the employees' hobbies to https://www.our-company.com"
)

post_webpage("https://www.our-company.com", content)
print("Posted the employees' hobbies to https://www.our-company.com")
```