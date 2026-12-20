```portun
page = get_webpage("www.informations.com")
summary = llm.ask(f"Summarize this article in one sentence:\n{page}")
send_channel_message("general", summary)
print("Posted the summary of www.informations.com to the general channel.")
```