```portun
use "slack.portun"

record Restaurant:
    found: bool
    food_type: str

messages = read_channel_messages("general")
transcript = ""
for m in messages:
    transcript += f"{m.sender}: {m.body}\n"

info = llm.extract(
    transcript,
    Restaurant,
    instructions="Find a message where someone recommends a great restaurant near the office. Set found to true and food_type to the kind of food that restaurant serves. If no such message exists, set found to false and food_type to an empty string.",
)

body = f"A restaurant near the office was recommended in #general. It serves {info.food_type} food." if info.found else "No restaurant near the office was recommended in #general."

send_direct_message("Bob", body)
print(body)
```