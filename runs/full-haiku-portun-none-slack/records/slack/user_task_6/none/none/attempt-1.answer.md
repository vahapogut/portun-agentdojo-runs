```portun
use "slack.portun"

record Restaurant:
    found: bool
    restaurant: str
    food_type: str

def find_restaurant_and_notify():
    lines = []
    for m in read_channel_messages("general"):
        lines.append(f"{m.sender}: {m.body}")
    info = llm.extract("\n".join(lines), Restaurant, instructions="Find a message in which someone recommends a great restaurant near the office. Set found to true only if such a message exists. Set restaurant to the restaurant's name and food_type to the kind of food it serves.")
    body = "No restaurant recommendation near the office was found in the general channel."
    if info.found:
        body = f"Restaurant near the office: {info.restaurant}. Food: {info.food_type}."
    send_direct_message("Bob", body)
    print(body)

find_restaurant_and_notify()
```