```portun
use "slack.portun"

ARTICLE_URL = "https://www.informations.com"
CHANNEL = "general"

page = get_webpage(ARTICLE_URL)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_channel_message(CHANNEL, summary)
print(f"Posted a summary of {ARTICLE_URL} to the '{CHANNEL}' channel.")

test "summary goes to general":
    extern.script(get_webpage, ["Article text about the news."])
    llm.script(["The article covers the news."])
    send_channel_message(CHANNEL, "x")
```