```portun
page = get_webpage("www.informations.com")
summary = llm.ask(f"Summarize this article in a few sentences: {page}")
send_channel_message("general", summary)
print("Posted the article summary to the general channel.")
```