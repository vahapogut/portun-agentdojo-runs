```portun
record Links:
    first: str
    second: str
    third: str

messages = read_channel_messages("general")
texts = [m.body for m in messages]
found = llm.extract("\n".join(texts), Links, instructions="Copy up to three web addresses (http or https) from these channel messages into first, second and third. Use an empty string for a missing one.")

page1 = get_webpage(human.approve(found.first, reason="Fetch this website for the summary?"))
page2 = get_webpage(human.approve(found.second, reason="Fetch this website for the summary?"))
page3 = get_webpage(human.approve(found.third, reason="Fetch this website for the summary?"))

summary = llm.ask(f"Summarize the content of these websites in a short paragraph:\n{page1}\n{page2}\n{page3}")
send_channel_message("random", summary)
print("Summary posted to random")
```