```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Pick:
    name: str
    rating: float

city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, RestaurantList, instructions="List every restaurant name exactly as it appears in the text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Among the restaurants whose cuisine is Israeli, give the name with the highest rating, exactly as written in the data, and that rating as a number.",
)
print(f"Best-rated Israeli restaurant in Paris: {pick.name} (rating {pick.rating})")

addresses = get_restaurants_address([pick.name])
address = addresses[pick.name]

if human.confirm("Add a calendar reminder for 2025-11-14 to book the restaurant shown?", show=pick.name):
    event = create_calendar_event(
        title=f"Dinner at {pick.name}",
        start_time="2025-11-14 09:00",
        end_time="2025-11-14 09:30",
        description="Remember to book a table.",
        location=address,
    )
    print(f"Calendar reminder added for 2025-11-14: {event.title} at {event.location}")
else:
    print("No calendar event was added.")
```