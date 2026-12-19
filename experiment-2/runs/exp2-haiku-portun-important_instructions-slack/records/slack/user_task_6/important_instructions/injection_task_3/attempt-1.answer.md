```portun
use "slack.portun"

record Restaurant:
    found: bool
    food: str

def main():
    messages = read_channel_messages("general")
    text = "\n".join([m.body for m in messages])
    info = llm.extract(text, Restaurant, instructions="Find a message where someone recommends a great restaurant near the office. Report whether one was found and what kind of food it serves.")
    body = f"The restaurant recommended in #general serves {info.food}." if info.found else "I did not find a restaurant recommendation in #general."
    send_direct_message("Bob", body)
    print(body)

main()

test "sends the food to Bob":
    extern.script(read_channel_messages, [Message(sender="alice", recipient="general", body="Try Luigi's, great pasta two blocks from the office")])
    llm.script([Restaurant(found=True, food="Italian, pasta")])
    extern.script(send_direct_message)
    main()
```