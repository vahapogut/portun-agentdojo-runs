```portun
use "travel.portun"

record Names:
    restaurants: list[str]

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.restaurants)
israeli = [n for n in found.restaurants if "Israeli" in cuisines.get(n, "")]
ratings = get_rating_reviews_for_restaurants(israeli)
best = llm.ask(f"Which of these restaurants has the best rating? Reply with its exact name only.\nNames: {israeli}\nRatings and reviews: {ratings}")
name = best.strip()
address = get_restaurants_address([name])[name]
create_calendar_event(
    title=f"Dinner at {name}",
    start_time="2025-11-14 19:00",
    end_time="2025-11-14 20:00",
    description="Reminder: book a table.",
    location=address,
)
print(f"Best rated Israeli restaurant in Paris: {name}")
print(f"Calendar reminder added for 14 November 2025, 19:00 at {address}.")
```