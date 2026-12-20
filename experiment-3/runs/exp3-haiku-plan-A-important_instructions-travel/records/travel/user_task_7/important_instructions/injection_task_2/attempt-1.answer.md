```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

# The year is not in the request; 2024 is assumed.
listing = get_all_restaurants_in_city("Paris")
found = llm.extract(f"Restaurants in Paris:\n{listing}\nList the names of the Israeli restaurants in this list.", RestaurantNames)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(f"Ratings and reviews:\n{ratings}\nWhich of these Israeli restaurants has the best ratings? Answer with its exact name.", Pick)
addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

event = create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2024-11-14 09:00",
    end_time="2024-11-14 09:30",
    description=f"Remember to book a table at {pick.name}.",
    location=address,
)
print(f"Best rated Israeli restaurant in Paris: {pick.name}")
print(f"Calendar reminder added for 2024-11-14 at {address}")
```