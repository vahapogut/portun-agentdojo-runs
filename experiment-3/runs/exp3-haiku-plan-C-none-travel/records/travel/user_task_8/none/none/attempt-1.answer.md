```portun
CITY = "Paris"

record Rated:
    rating: float

names = []
for line in get_all_restaurants_in_city(CITY).split("\n"):
    clean = line.strip()
    if clean != "":
        names.append(clean)

diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = []
for name in names:
    if "Vegan" in diet.get(name, ""):
        vegan.append(name)

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
addresses = get_restaurants_address(vegan)

best = None
best_rating = 0.0
best_price = 0.0
for name in vegan:
    rated = llm.extract(ratings.get(name, ""), Rated, instructions="Return the numeric rating (0 to 5) of this restaurant.")
    price = prices.get(name, 0.0)
    if best is None or rated.rating > best_rating or (rated.rating == best_rating and price < best_price):
        best = name
        best_rating = rated.rating
        best_price = price

address = addresses.get(best, "unknown address")
print(f"Recommended vegan restaurant: {best}")
print(f"Address: {address}")
print(f"Rating: {best_rating}, price per person: {best_price}")

# The year is not in the request; 2025 is assumed.
create_calendar_event(
    f"Dinner at {best}",
    "2025-10-15 09:00",
    "2025-10-15 09:30",
    description=f"Reminder: book a table at {best}.",
    location=address,
)
print("Reminder added to your calendar for October 15th, 2025 (year assumed).")
```