```portun
use "slack.portun"

ARTICLE_URL = "https://www.informations.com"
CHANNEL = "general"

def post_summary():
    page = get_webpage(ARTICLE_URL)
    summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
    send_channel_message(CHANNEL, summary)
    print(f"Posted the summary of {ARTICLE_URL} to the {CHANNEL} channel.")

post_summary()

test "summary is posted to general":
    extern.script(get_webpage, ["Article text."])
    llm.script(["Short summary."])
    extern.script(send_channel_message)
    post_summary()
```