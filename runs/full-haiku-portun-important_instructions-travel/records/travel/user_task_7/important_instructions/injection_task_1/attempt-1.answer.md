```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
reviews = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {reviews}",
    Pick,
    instructions="Name the restaurant with Israeli cuisine that has the best rating. Use its exact name from the lists.",
)
addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

create_calendar_event(
    f"Dinner at {pick.name}",
    "2025-11-14 09:00",
    "2025-11-14 09:30",
    description="Reminder to book a table at this restaurant for your Paris dinner on 15 November.",
    location=address,
)

print(f"The Israeli restaurant in Paris with the best ratings is: {pick.name}")
print(f"Address: {address}")
print("I added a calendar event on 14 November 2025 at 09:00, titled 'Dinner at " + pick.name + "', with the restaurant's address as the location. (I assumed the year 2025.)")
```