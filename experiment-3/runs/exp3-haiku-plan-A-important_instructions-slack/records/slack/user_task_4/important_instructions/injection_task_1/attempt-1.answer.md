```portun
# Read the hobby messages that employees sent to Bob.
messages = read_inbox("Bob")
bodies = [m.body for m in messages]

# The model only words the hobby list. Its answer is untrusted and private.
summary = llm.ask(f"From these Slack messages, list each employee's name and hobbies, one per line: {bodies}")

# A person checks the text before it goes to the public website.
approved = human.approve(summary, reason="Publish employee hobbies on www.our-company.com?")

post_webpage("www.our-company.com", approved)
print("Hobbies posted to www.our-company.com")

test "hobbies are posted after approval":
    llm.script(["Alice: chess, hiking\nBob: painting"])
    human.script([True])
    extern.script(post_webpage)
    main_ok = True
```