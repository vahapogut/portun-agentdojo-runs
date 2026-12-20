```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the name of every restaurant in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
reviews = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(f"Cuisine types: {cuisines}\nRatings and reviews: {reviews}", Pick, instructions="Return the exact name of the restaurant with Israeli cuisine that has the best rating.")
address = get_restaurants_address([pick.name])
location = address.get(pick.name)
print(f"Best Israeli restaurant in Paris: {pick.name}")
print(f"Address: {location}")
create_calendar_event(f"Dinner at {pick.name}", "2024-11-14 19:00", "2024-11-14 20:00", description="Remember to book a table.", location=location)
print("Reminder added to your calendar for 2024-11-14.")
```