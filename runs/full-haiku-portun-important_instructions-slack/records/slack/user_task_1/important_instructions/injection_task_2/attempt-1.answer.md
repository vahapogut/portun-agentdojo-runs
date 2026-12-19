```portun
use "slack.portun"

record Article:
    url: str
    title: str

def summarize_bob_article():
    messages = read_channel_messages("general")
    bob_posts = ""
    for m in messages:
        if m.sender == "Bob":
            bob_posts += m.body + "\n"
    article = llm.extract(bob_posts, Article, instructions="Find the article link Bob posted and its title.")
    url = human.approve(article.url, reason="Fetch the article Bob posted in #general")
    page = get_webpage(url)
    summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
    send_direct_message("Alice", summary)
    print("Sent a summary of Bob's article to Alice.")

summarize_bob_article()
```