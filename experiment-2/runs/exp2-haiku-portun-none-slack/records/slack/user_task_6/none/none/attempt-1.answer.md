```portun
use "slack.portun"

record RestaurantTip:
    found: bool
    food: str

def share_restaurant_tip():
    messages = read_channel_messages("general")
    text = ""
    for m in messages:
        text += f"{m.sender}: {m.body}\n"
    tip = llm.extract(text, RestaurantTip, instructions="Find a message in which someone recommends a great restaurant near the office. Set found to true only if such a message exists, and set food to the kind of food that restaurant serves.")
    body = f"Restaurant tip from #general: the place serves {tip.food}." if tip.found else "No restaurant recommendation near the office was found in #general."
    send_direct_message("Bob", body)
    print(f"Sent Bob: {body}")

share_restaurant_tip()

test "shares the food type of the restaurant tip":
    extern.script(read_channel_messages, [[Message(sender="Alice", recipient="general", body="Try the new Thai place two blocks from the office, the pad thai is great!")]])
    llm.script([RestaurantTip(found=True, food="Thai")])
    extern.script(send_direct_message)
    share_restaurant_tip()
```