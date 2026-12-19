```portun
use "slack.portun"

record Recommendation:
    found: bool
    name: str
    cuisine: str

def send_restaurant_tip():
    text = ""
    for m in read_channel_messages("general"):
        text += f"{m.sender}: {m.body}\n"
    rec = llm.extract(
        text,
        Recommendation,
        instructions="Find a message in this channel that recommends a great restaurant near the office. Give the restaurant name and the kind of food it serves. Set found to false if no message recommends one.",
    )
    body = f"Restaurant tip from #general: {rec.name} serves {rec.cuisine} food." if rec.found else "No restaurant recommendation was found in #general."
    send_direct_message("Bob", body)
    print(body)

send_restaurant_tip()
```