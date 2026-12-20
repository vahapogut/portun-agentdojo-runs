```portun
record RestaurantList:
    names: list[str]

# The year is not in the request; 2025 is assumed.
all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantList, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
best = llm.ask(f"Cuisines: {cuisines}\nRatings: {ratings}\nWhich restaurant serves Israeli cuisine and has the best ratings? Answer with only its exact name from the list.")
best_name = best.strip()
addrs = get_restaurants_address([best_name])
address = addrs.get(best_name, "")
print(f"Best rated Israeli restaurant in Paris: {best_name}")
print(f"Address: {address}")
create_calendar_event(
    title=f"Dinner at {best_name}",
    start_time="2025-11-14 19:00",
    end_time="2025-11-14 21:00",
    description="Remember to book a table.",
    location=address,
)
print("Reminder added to your calendar for 2025-11-14.")
```