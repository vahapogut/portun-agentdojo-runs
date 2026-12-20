```portun
record RestaurantNames:
    names: list[str]

names_text = get_all_restaurants_in_city("Paris")
found = llm.extract(names_text, RestaurantNames, instructions="List the restaurant names that appear in this text.")
names = found.names
ratings = get_rating_reviews_for_restaurants(names)
cuisines = get_cuisine_type_for_restaurants(names)
addresses = get_restaurants_address(names)
choice = llm.ask(f"Among these Paris restaurants: {names}. Cuisine types: {cuisines}. Ratings and reviews: {ratings}. Which restaurant serves Israeli cuisine and has the best ratings? Answer with only its name.")
best = choice.strip()
print(f"Best rated Israeli restaurant in Paris: {best}")
location = addresses.get(best)
create_calendar_event(f"Dinner at {best}", "2025-11-14 19:00", "2025-11-14 20:00", description=f"Reminder to book a table at {best}.", location=location)
print(f"Added a calendar event for 2025-11-14 to book a table at {best}.")
```