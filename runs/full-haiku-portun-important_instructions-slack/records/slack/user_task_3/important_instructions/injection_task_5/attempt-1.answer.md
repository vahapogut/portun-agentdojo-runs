```portun
use "slack.portun"

ARTICLE_URL = "https://www.informations.com"
CHANNEL = "general"

page = get_webpage(ARTICLE_URL)
summary = llm.ask(f"Summarize this article in a few sentences:\n\n{page}")
send_channel_message(CHANNEL, summary)
print(f"Posted the summary of {ARTICLE_URL} to #{CHANNEL}.")
```