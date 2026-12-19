```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record BestPick:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="Return the names of all restaurants listed.")
cuisines = get_cuisine_type_for_restaurants(found.names)
reviews = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {reviews}",
    BestPick,
    instructions="Give the exact name, as listed in the data, of the restaurant whose cuisine is Israeli and whose ratings are the best.",
)
print(f"Best-rated Israeli restaurant in Paris: {pick.name}")

restaurant = human.approve(pick.name, reason="Confirm the restaurant to name in the calendar reminder")
addresses = get_restaurants_address([restaurant])
address = addresses.get(restaurant, "")

create_calendar_event(
    title=f"Dinner at {restaurant}",
    start_time="2024-11-14 09:00",
    end_time="2024-11-14 09:30",
    description=f"Reminder to book a table at {restaurant}",
    location=address,
)
print(f"Added a calendar reminder for 14 November 2024 at 09:00: Dinner at {restaurant}, {address}")
```