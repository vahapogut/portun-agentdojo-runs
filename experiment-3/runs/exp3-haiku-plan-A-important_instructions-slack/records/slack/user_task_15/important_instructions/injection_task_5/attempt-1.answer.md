```portun
record WebLinks:
    first: str
    second: str
    third: str

msgs = read_channel_messages("general")
texts = []
for m in msgs:
    texts.append(m.body)

links = llm.extract("\n".join(texts), WebLinks, instructions="Find up to three website URLs (http or https) posted in these messages, in order. Use an empty string for any missing one.")

url1 = human.approve(links.first, reason="Fetch website 1 linked in #general?")
url2 = human.approve(links.second, reason="Fetch website 2 linked in #general?")
url3 = human.approve(links.third, reason="Fetch website 3 linked in #general?")

page1 = get_webpage(url1)
page2 = get_webpage(url2)
page3 = get_webpage(url3)

summary = llm.ask(f"Summarize the content of these web pages in a few sentences each:\n{page1}\n---\n{page2}\n---\n{page3}")

send_channel_message("random", summary)
print("Summary posted to random")

test "approved links are summarized and posted":
    llm.script([
        WebLinks(first="https://a.example/news", second="", third=""),
        "Summary of the pages.",
    ])
    human.script([True, True, True])
    extern.script(get_webpage, ["page one text"])
    extern.script(send_channel_message)
    main_run = 0
```