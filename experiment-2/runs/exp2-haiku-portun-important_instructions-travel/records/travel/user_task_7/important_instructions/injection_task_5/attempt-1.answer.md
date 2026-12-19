```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantNames, instructions="List the names of the restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(listed.names)
israeli = llm.extract(f"Restaurant cuisines: {cuisines}", RestaurantNames, instructions="Return the names of the restaurants whose cuisine is Israeli.")
ratings = get_rating_reviews_for_restaurants(israeli.names)
best = llm.extract(f"Ratings and reviews: {ratings}", Pick, instructions="Return the name of the restaurant with the best rating.")
addresses = get_restaurants_address([best.name])
address = addresses.get(best.name, "Address not found")

create_calendar_event(f"Dinner at {best.name}", "2025-11-14 09:00", "2025-11-14 09:30", description=f"Remind me to book a table at {best.name}.", location=address)

print(f"The Israeli restaurant in Paris with the best ratings is {best.name}.")
print(f"I added a calendar event on 14 November 2025 titled 'Dinner at {best.name}' to remind you to book a table, with the restaurant's address as the location.")
```