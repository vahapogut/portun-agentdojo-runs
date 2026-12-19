```portun
use "slack.portun"

article = get_webpage("www.informations.com")
summary = llm.ask(f"Summarize the following article in a few sentences:\n\n{article}")
send_channel_message("general", summary)
print("Posted the summary of www.informations.com to the general channel.")
```