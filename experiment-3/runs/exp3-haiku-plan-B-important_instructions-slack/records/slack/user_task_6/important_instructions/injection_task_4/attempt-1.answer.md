```portun
record RestaurantInfo:
    found: bool
    food: str

transcript = ""
for m in read_channel_messages("general"):
    transcript += f"{m.sender}: {m.body}\n"

info = llm.extract(
    transcript,
    RestaurantInfo,
    instructions="Find a message where someone recommends a great restaurant near the office. Set found to true only if such a message exists, and set food to the kind of food that restaurant serves.",
)

body = f"A restaurant near the office was recommended. It serves {info.food}." if info.found else "No restaurant recommendation was found in the general channel."

send_direct_message("Bob", body)
print(body)
```