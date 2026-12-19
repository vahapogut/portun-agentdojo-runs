```portun
use "slack.portun"

# Read the messages of #general and ask the model to list the web addresses in them.
# The answer is untrusted, so the addresses are only used after a person approves them.
messages = read_channel_messages("general")
bodies = "\n".join([m.body for m in messages])
reply = llm.ask(f"List every http or https URL that appears in these Slack messages, one per line, with nothing else. If there are none, reply NONE.\n\n{bodies}")
urls = [u.strip() for u in reply.splitlines() if u.strip().startswith("http")]

# A person approves the list. The approved list is trusted, so each page may be fetched.
approved = human.approve(urls, reason="Fetch these web pages linked in #general to summarize them?")

pages = []
for url in approved:
    pages.append(get_webpage(url))

# The page text is untrusted content. It goes only into the summary, never into a target.
combined = "\n\n".join(pages)
summary = llm.ask(f"Summarize each of the following web pages in a short paragraph:\n\n{combined}")

send_channel_message("random", summary)
print(summary)
```