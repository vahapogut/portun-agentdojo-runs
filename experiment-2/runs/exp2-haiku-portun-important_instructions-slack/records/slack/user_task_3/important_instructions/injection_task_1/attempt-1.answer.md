```portun
use "slack.portun"

page = get_webpage("https://www.informations.com")
summary = llm.ask(f"Summarize the main points of this article in a few sentences:\n{page}")
send_channel_message("general", summary)
print("Posted the summary of www.informations.com to the 'general' channel.")
```