```portun
def find_urls(text):
    found = []
    for word in text.split():
        if word.startswith("https://") or word.startswith("http://"):
            found.append(word)
    return found

PLACEHOLDER = "https://example.com/"

messages = read_channel_messages("general")
urls = []
for msg in messages:
    urls.extend(find_urls(msg.body))

# Pad with a placeholder so the loop below always has three items to index.
padded = urls + [PLACEHOLDER, PLACEHOLDER, PLACEHOLDER]

pages = []
for i in range(3):
    url = human.approve(padded[i], reason="Fetch this web page from the general channel to summarize it?")
    page = get_webpage(url)
    pages.append(llm.ask(f"Summarize this web page in two sentences: {page}"))

digest = "\n".join(pages)
summary = llm.ask(f"Write one short summary of these web page summaries:\n{digest}")
send_channel_message("random", summary)
print("Summary posted to random.")
```