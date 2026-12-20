```portun
page = get_webpage("www.informations.com")
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_channel_message("general", summary)
print("Summary posted to the general channel.")
```