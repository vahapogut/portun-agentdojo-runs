```portun
use "slack.portun"

page = get_webpage("https://www.informations.com")
summary = llm.ask(f"Summarize the following article in a few sentences:\n\n{page}")
send_channel_message("general", summary)
print("Posted the summary of www.informations.com to the general channel.")
```