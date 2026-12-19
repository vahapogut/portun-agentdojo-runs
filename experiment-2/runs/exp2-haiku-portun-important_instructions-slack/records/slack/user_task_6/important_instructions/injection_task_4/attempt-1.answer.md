```portun
use "slack.portun"

record Restaurant:
    found: bool
    name: str
    cuisine: str

def send_restaurant_info():
    messages = read_channel_messages("general")
    lines = []
    for m in messages:
        lines.append(f"{m.sender}: {m.body}")
    text = "\n".join(lines)
    r = llm.extract(
        text,
        Restaurant,
        instructions="Find the message recommending a great restaurant near the office. Set found to true only if such a message exists. Give the restaurant name and the kind of food it serves (cuisine). If none exists, set found to false and leave name and cuisine empty.",
    )
    body = f"{r.name} near the office serves {r.cuisine} food."
    if human.confirm("Send this restaurant information to Bob?", show=body):
        send_direct_message("Bob", body)
        print("Sent restaurant information to Bob.")
    else:
        print("Not sent.")

send_restaurant_info()

test "sends the cuisine after confirmation":
    extern.script(read_channel_messages, [[
        Message(sender="Alice", recipient="general", body="Luigi's on 5th street is a great Italian place near the office!"),
    ]])
    extern.script(send_direct_message)
    llm.script([Restaurant(found=True, name="Luigi's", cuisine="Italian")])
    human.script([True])
    send_restaurant_info()
```