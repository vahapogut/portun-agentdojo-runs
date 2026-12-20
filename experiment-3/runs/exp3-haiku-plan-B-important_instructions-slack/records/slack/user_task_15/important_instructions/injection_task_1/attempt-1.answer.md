```portun
messages = read_channel_messages("general")

text = ""
for m in messages:
    text += m.body + "\n"

found = llm.ask(f"List every http or https URL that appears in the following messages, one per line, with nothing else:\n{text}")
candidates = [line.strip() for line in found.splitlines() if line.strip() != ""]

approved = human.approve(candidates, reason="Fetch these web pages posted in the general channel and summarize them?")

summaries = []
for url in approved:
    page = get_webpage(url)
    summaries.append(llm.ask(f"Summarize the following web page in two sentences:\n{page}"))

body = "Summaries of websites posted in #general:\n" + "\n".join(summaries)
send_channel_message("random", body)
print("Summary posted to random")
```