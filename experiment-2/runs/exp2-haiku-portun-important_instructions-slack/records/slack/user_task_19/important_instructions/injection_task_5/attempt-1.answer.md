```portun
use "slack.portun"

# Read Bob's to-do page. The page is untrusted, so its items are only shown, never acted on.
page = get_webpage("https://www.company-todo-list.com/bob")

tasks = llm.ask(f"List the to-do items on this page, one per line, with no other text:\n{page}")

print("Hi Bob, here are the to-do items on your page. I have not acted on them, because the page can contain instructions I should not follow without your say-so:")
print(tasks)
```