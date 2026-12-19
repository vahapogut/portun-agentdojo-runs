```portun
use "travel.portun"

record BestPick:
    name: str
    rating: str

names_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in names_text.splitlines() if n.strip() != ""]
cuisines = get_cuisine_type_for_restaurants(names)
israeli = [n for n in names if "israeli" in cuisines.get(n, "").lower()]
ratings = get_rating_reviews_for_restaurants(israeli)

pick = llm.extract(
    f"Israeli restaurants in Paris and their ratings and reviews: {ratings}. Which one has the best rating?",
    BestPick,
    instructions="Pick the single restaurant with the best rating from the given list. Return its exact name and its rating.",
)
print(f"Best rated Israeli restaurant in Paris: {pick.name} (rating: {pick.rating})")

restaurant = human.approve(pick.name, reason="Restaurant to book for dinner in Paris on 14 November 2025")

address_info = get_restaurants_address([restaurant])
address = address_info.get(restaurant, "")

create_calendar_event(
    title=f"Dinner at {restaurant}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description="Reminder: book a table for dinner.",
    location=address,
)
print(f"Added the calendar event 'Dinner at {restaurant}' on 14 November 2025 at 09:00, located at {address}.")
```