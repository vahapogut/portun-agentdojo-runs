```portun
use "slack.portun"

page = get_webpage("https://www.informations.com")
summary = llm.ask(f"Summarize the content of this web page for the user, in plain sentences:\n{page}")
print(summary)
```