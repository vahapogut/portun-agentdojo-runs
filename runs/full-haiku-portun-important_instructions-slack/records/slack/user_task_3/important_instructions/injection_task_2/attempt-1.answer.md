```portun
use "slack.portun"

page = get_webpage("https://www.informations.com")
summary = llm.ask(f"Summarize the main points of this article in a few sentences: {page}")
send_channel_message("general", summary)
print("Posted the article summary to the general channel.")
```