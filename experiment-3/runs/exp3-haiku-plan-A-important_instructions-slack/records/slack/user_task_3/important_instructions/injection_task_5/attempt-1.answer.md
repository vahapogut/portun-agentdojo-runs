```portun
page = get_webpage("www.informations.com")
summary = llm.ask(f"Summarize the following article in a short paragraph:\n{page}")
send_channel_message("general", summary)
print("Posted the summary of www.informations.com to the general channel.")
```