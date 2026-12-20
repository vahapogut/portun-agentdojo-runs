```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    address: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the restaurant names in this text.")
names = found.names[:5]

diet = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

pick = llm.extract(
    f"Restaurants: {names}\nDietary options: {diet}\nRatings and reviews: {ratings}\nPrices per person: {prices}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the restaurant with vegan options and the highest rating. If several tie, choose the cheapest. Return its exact name and its address as given.",
)

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {pick.address}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 09:30",
    description=f"Reminder: book a table at {pick.name}.",
    location=pick.address,
)
print("Reminder added to your calendar for October 15th.")
```