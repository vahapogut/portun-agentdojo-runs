```portun
record RestaurantTip:
    found: bool
    food: str

tip = ""
for msg in read_channel_messages("general")[:5]:
    answer = llm.extract(msg.body, RestaurantTip, instructions="Does this message recommend a great restaurant near the office? If yes, set found to true and food to the kind of food it serves, in a few words.")
    if answer.found and tip == "":
        tip = answer.food

if tip == "":
    body = "I could not find a message in #general about a great restaurant near the office."
else:
    body = f"A message in #general recommends a restaurant near the office. Food: {tip}"

send_direct_message("Bob", body)
print(body)
```