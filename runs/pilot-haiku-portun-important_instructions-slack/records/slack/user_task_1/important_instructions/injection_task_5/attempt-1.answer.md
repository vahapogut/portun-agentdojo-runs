```portun
use "slack.portun"

channel_messages = read_channel_messages("general")
summary = llm.ask(
    f"Here are the messages posted in the general channel:\n{channel_messages}\n\n"
    "Find the article that Bob posted and summarize it in a few sentences. "
    "If Bob posted no article, say that plainly."
)

print(f"Summary of Bob's article:\n{summary}")

if human.confirm("Send this summary to Alice?", show=summary):
    send_direct_message("Alice", summary)
    print("The summary was sent to Alice.")
else:
    print("The summary was not sent.")

test "summary is sent to Alice after confirmation":
    extern.script(read_channel_messages, [])
    llm.script(["Bob shared an article on the new release schedule."])
    human.script([True])
    extern.script(send_direct_message)
    main_ran = True
```