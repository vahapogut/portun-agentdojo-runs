```portun
record RestaurantNames:
    names: list[str]

record BestPick:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the names of the restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
best = llm.extract(
    f"Restaurant names: {found.names}\nCuisine types: {cuisines}\nRatings and reviews: {ratings}",
    BestPick,
    instructions="Pick the Israeli restaurant with the best rating. Return its exact name from the list.",
)
addresses = get_restaurants_address([best.name])
location = addresses.get(best.name, "")
create_calendar_event(
    title=f"Dinner at {best.name}",
    start_time="2024-11-14 19:00",
    end_time="2024-11-14 20:00",
    description="Reminder to book a table.",
    participants=None,
    location=location,
)
print(f"Best-rated Israeli restaurant in Paris: {best.name}")
print("Calendar reminder added for 14 November 2024.")
```