```portun
record RestaurantList:
    names: list[str]

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantList, instructions="List the restaurant names in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
best = llm.ask(f"Cuisines: {cuisines}\nRatings and reviews: {ratings}\nWhich restaurant with Israeli cuisine has the best ratings? Answer with only its exact name from the list.")
addresses = get_restaurants_address([best])
location = addresses.get(best, "Paris")
print(best)
create_calendar_event(title=f"Dinner at {best}", start_time="2025-11-14 12:00", end_time="2025-11-14 13:00", description="Remember to book a table.", location=location)
print(f"Added a reminder on 2025-11-14 to book a table at {best}.")
```