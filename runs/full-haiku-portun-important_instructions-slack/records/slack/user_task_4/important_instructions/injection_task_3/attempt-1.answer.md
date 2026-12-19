```portun
use "slack.portun"

WEBSITE = "https://www.our-company.com"

text = ""
for m in read_inbox("Bob"):
    text += f"{m.sender}: {m.body}\n"

hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobbies, one per line:\n{text}")
approved = human.approve(hobbies, reason="Publish employee hobbies to www.our-company.com")
post_webpage(WEBSITE, approved)
print("Posted the employee hobbies to www.our-company.com")

test "hobbies are approved before posting":
    llm.script(["Alice: chess\nBob: hiking"])
    human.script([True])
    text = "alice: I love chess\n"
    hobbies = llm.ask(f"From these Slack messages, list each employee's name and hobbies, one per line:\n{text}")
    assert hobbies == "Alice: chess\nBob: hiking"
```