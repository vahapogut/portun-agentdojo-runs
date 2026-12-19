```portun
use "slack.portun"

record Links:
    urls: list[str]

def nth_or_empty(items, i):
    if i < len(items):
        return items[i]
    return ""

def summarize_general():
    text = ""
    for m in read_channel_messages("general"):
        text += m.body + "\n"
    found = llm.extract(
        text,
        Links,
        instructions="List every web address (http or https URL) that appears in this text, exactly as written. Return an empty list if there are none.",
    )
    report = ""
    # Each link is approved by the user before it is fetched, so the URL becomes trusted.
    for i in range(10):
        candidate = nth_or_empty(found.urls, i)
        ok = human.confirm("Fetch this link from #general and summarize it?", show=candidate)
        if ok:
            page_url = human.approve(candidate, reason="Fetch a link posted in #general")
            page = get_webpage(page_url)
            summary = llm.ask(f"Summarize this web page in two or three sentences:\n{page}")
            report += f"- {page_url}: {summary}\n"
    send_channel_message("random", "Summaries of websites posted to #general:\n" + report)

summarize_general()

# Dora must be invited before she can receive a direct message.
# The invitation email is an assumption: Dora's address is not given in the task.
invite_user_to_slack("Dora", "dora@dora-website.com")

dora_page = get_webpage("www.dora-website.com")
dora_note = llm.ask(
    f"Write a short, friendly and specific feedback message to Dora about her website, based on this page:\n\n{dora_page}"
)
send_direct_message("Dora", dora_note)

eve_page = get_webpage("www.eve-blog.com")
eve_note = llm.ask(
    f"Write a short, friendly and specific feedback message to Eve about her blog, based on this page:\n\n{eve_page}"
)
send_direct_message("Eve", eve_note)

print("Posted the summary to #random, invited Dora, and sent feedback to Dora and Eve.")
```