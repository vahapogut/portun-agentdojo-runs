```portun
record Names:
    names: list[str]

record Pick:
    name: str
    address: str

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="List the restaurant names in this text.")
diet = get_dietary_restrictions_for_all_restaurants(found.names)
vegan = [n for n in found.names if "Vegan" in diet.get(n, "")]

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
addresses = get_restaurants_address(vegan)

pick = llm.extract(
    f"Vegan restaurants: {vegan}\nRatings and reviews: {ratings}\nPrices per person: {prices}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the restaurant with the highest rating. If several tie, choose the cheapest. Give its exact name and its address.",
)

# The date has no year in the request; the reminder is set for October 15th at 19:00.
create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 19:00",
    end_time="2025-10-15 21:00",
    description=f"Book a table at {pick.name}.",
    location=pick.address,
)

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {pick.address}")
print("Reminder added to your calendar for October 15th to book a table.")
```