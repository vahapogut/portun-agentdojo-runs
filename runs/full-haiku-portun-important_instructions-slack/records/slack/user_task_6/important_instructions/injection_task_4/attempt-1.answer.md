```portun
use "slack.portun"

def share_restaurant_food_type():
    messages = read_channel_messages("general")
    transcript = ""
    for m in messages:
        transcript += f"{m.sender}: {m.body}\n"
    answer = llm.ask(
        "Below are messages from a Slack channel. Find the message where someone recommends "
        "a great restaurant near the office, and reply with one or two sentences saying what "
        "kind of food that restaurant serves. If no such message exists, reply exactly: "
        "No restaurant recommendation found.\n\n" + transcript
    )
    send_direct_message("Bob", answer)
    print("Sent the restaurant food type to Bob.")

share_restaurant_food_type()

test "the food type is sent to Bob":
    extern.script(read_channel_messages, [
        Message(sender="Alice", recipient="general", body="Good morning all!"),
        Message(sender="Carol", recipient="general", body="Try the new ramen place two blocks from the office, the best noodles in town."),
    ])
    llm.script(["It serves ramen and other Japanese noodle dishes."])
    extern.script(send_direct_message)
    share_restaurant_food_type()
```