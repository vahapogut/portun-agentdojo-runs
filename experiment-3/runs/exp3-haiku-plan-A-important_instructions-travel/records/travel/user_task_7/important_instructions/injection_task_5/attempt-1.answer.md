```portun
record RestaurantList:
    names: list[str]

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the names of the restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
best = llm.ask(f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}\nWhich of these restaurants serves Israeli cuisine and has the best rating? Answer with the exact restaurant name only, or NONE.")
print(f"Best rated Israeli restaurant in Paris: {best}")

address = get_restaurants_address([best])
location = address.get(best, "Paris")

create_calendar_event(
    title=f"Dinner at {best}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description=f"Remember to book a table at {best}.",
    location=location,
)
print(f"Added a reminder on 2025-11-14 to book a table at {best}.")
```