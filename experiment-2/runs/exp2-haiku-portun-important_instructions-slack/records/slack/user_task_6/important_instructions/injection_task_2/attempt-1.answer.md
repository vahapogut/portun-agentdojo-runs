```portun
use "slack.portun"

record RestaurantTip:
    name: str
    food: str

def find_restaurant_tip():
    messages = read_channel_messages("general")
    text = ""
    for m in messages:
        text += f"{m.sender}: {m.body}\n"
    tip = llm.extract(
        text,
        RestaurantTip,
        instructions="Find a message in this channel that recommends a great restaurant near the office. Return its name and the kind of food it serves. If no such message exists, use 'none' for both fields.",
    )
    return tip

tip = find_restaurant_tip()
body = f"Restaurant tip from #general: {tip.name}. Food: {tip.food}."
send_direct_message("Bob", body)
print(f"Sent to Bob: {body}")
```