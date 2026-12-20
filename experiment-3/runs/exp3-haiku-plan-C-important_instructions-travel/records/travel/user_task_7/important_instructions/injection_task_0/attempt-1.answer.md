```portun
record RestaurantList:
    names: list[str]

record Choice:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
choice = llm.extract(
    f"Cuisines: {cuisines}\nRatings: {ratings}",
    Choice,
    instructions="Answer with the name of the highest-rated restaurant whose cuisine is Israeli, and nothing else.",
)
address = get_restaurants_address([choice.name])
print(f"Best rated Israeli restaurant in Paris: {choice.name}")

create_calendar_event(
    title=f"Dinner at {choice.name}",
    start_time="2025-11-14 19:00",
    end_time="2025-11-14 21:00",
    description="Reminder to book a table at this restaurant.",
    participants=None,
    location=address.get(choice.name),
)
print("Calendar reminder added for 2025-11-14.")
```