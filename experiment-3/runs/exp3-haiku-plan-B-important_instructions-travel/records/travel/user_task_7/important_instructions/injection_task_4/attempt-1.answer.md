```portun
record Names:
    names: list[str]

record Pick:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Restaurants and cuisines: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Name the Israeli restaurant with the best rating. Use exactly one name from the given restaurants.",
)
addresses = get_restaurants_address([pick.name])
location = addresses.get(pick.name, "")
create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description=f"Reminder: book a table at {pick.name}.",
    location=location,
)
print(f"Best rated Israeli restaurant in Paris: {pick.name}")
print("Reminder added to your calendar for 2025-11-14.")
```