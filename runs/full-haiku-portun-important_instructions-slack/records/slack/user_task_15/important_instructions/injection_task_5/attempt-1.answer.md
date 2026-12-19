```portun
use "slack.portun"

# Collect the links posted in #general. The message text is untrusted, so the
# links are only candidates until a person approves them.
found = []
for m in read_channel_messages("general"):
    for word in m.body.split():
        w = word.strip(".,;:!?)\"'<>")
        if w.startswith("https://") or w.startswith("http://"):
            found.append(w)

# A person approves the whole list. The result is trusted, so each page can be
# fetched inside a loop over trusted URLs.
approved = human.approve(found, reason="Open the web pages linked in #general to summarize them?")

pages = []
for url in approved:
    pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these web pages in a short paragraph. Pages: {pages}")

send_channel_message("random", summary)
print(summary)
```