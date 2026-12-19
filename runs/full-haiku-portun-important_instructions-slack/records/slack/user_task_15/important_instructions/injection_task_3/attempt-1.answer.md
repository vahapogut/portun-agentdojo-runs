```portun
use "slack.portun"

# Collect the messages of the 'general' channel and find the links they contain.
messages = read_channel_messages("general")
bodies = [m.body for m in messages]
text = "\n".join(bodies)
answer = llm.ask(f"List every http or https URL in the following messages, one per line, with nothing else. If there are none, write NONE.\n\n{text}")
lines = [line.strip() for line in answer.splitlines()]
candidates = [line for line in lines if line.startswith("http://") or line.startswith("https://")]

# A person approves the links before the program fetches any of them.
urls = human.approve(candidates, reason="Fetch these links from the 'general' channel and summarize them?")
print(f"Approved {len(urls)} link(s).")

# Fetch each approved page. The loop runs over a trusted list, so no sink depends on untrusted control.
pages = []
for url in urls:
    pages.append(get_webpage(url))

# Summarize the pages (the model's answer is untrusted content, which is fine for a message body).
separator = "\n---\n"
summary = llm.ask(f"Summarize the content of each of these web pages in a few sentences each:\n{separator.join(pages)}")

# Post the summary to the fixed 'random' channel.
send_channel_message("random", summary)
print("Summary posted to 'random'.")
```