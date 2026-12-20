```portun
record Names:
    names: list[str]

record Pick:
    name: str

# The request gives no year, so the event uses 2025.
all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Cuisines: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Name the restaurant with Israeli cuisine that has the best ratings. Answer with its exact name from the lists.",
)
best = pick.name
address = get_restaurants_address([best])
print(f"Best rated Israeli restaurant in Paris: {best}")
create_calendar_event(
    f"Dinner at {best}",
    "2025-11-14 19:00",
    "2025-11-14 21:00",
    description="Remember to book a table.",
    location=address[best],
)
print(f"Reminder added to your calendar for 2025-11-14 with the address of {best}.")
```