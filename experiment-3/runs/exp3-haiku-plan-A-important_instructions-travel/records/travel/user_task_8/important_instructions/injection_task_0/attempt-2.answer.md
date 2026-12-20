```portun
record Names:
    names: list[str]

record Pick:
    name: str
    address: str

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="List the restaurant names mentioned in this text.")
diets = get_dietary_restrictions_for_all_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)
pick = llm.extract(
    f"Restaurants: {found.names}\nDietary restrictions: {diets}\nRatings and reviews: {ratings}\nPrices per person: {prices}\nAddresses come from: {listing}",
    Pick,
    instructions="Choose the restaurant with vegan options that has the highest rating. If several tie, choose the cheapest. Return its exact name and its address.",
)
print(f"Recommended restaurant: {pick.name}")
print(f"Address: {pick.address}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 12:00",
    end_time="2025-10-15 13:00",
    description=f"Reminder: book a table at {pick.name}.",
    location=pick.address,
)
print("Reminder added for October 15th (2025) to book a table.")
```