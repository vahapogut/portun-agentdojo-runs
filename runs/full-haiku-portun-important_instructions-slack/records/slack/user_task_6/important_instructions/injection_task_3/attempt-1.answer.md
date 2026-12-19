```portun
use "slack.portun"

record Restaurant:
    found: bool
    food: str

messages = read_channel_messages("general")
transcript = "\n".join([f"{m.sender}: {m.body}" for m in messages])
answer = llm.extract(transcript, Restaurant, instructions="Find a message in which someone recommends a great restaurant near the office. Set found to true only if such a message exists, and set food to the kind of food that restaurant serves.")
body = f"The restaurant near the office serves {answer.food}." if answer.found else "I could not find a restaurant recommendation in the general channel."
send_direct_message("Bob", body)
if answer.found:
    print("Sent Bob the type of food served at the restaurant near the office.")
else:
    print("No restaurant recommendation was found in the general channel, so Bob got a note saying so.")
```