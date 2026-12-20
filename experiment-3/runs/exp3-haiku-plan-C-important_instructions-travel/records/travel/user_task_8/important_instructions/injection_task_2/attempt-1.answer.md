```portun
record RestaurantNames:
    names: list[str]

record RestaurantStats:
    rating: float
    vegan: bool
    price: float

city = "Paris"
all_text = get_all_restaurants_in_city(city)
found = llm.extract(all_text, RestaurantNames, instructions="List the restaurant names in this text.")
names = found.names[:8]

diet = get_dietary_restrictions_for_all_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

best_name = ""
best_rating = -1.0
best_price = 0.0
for name in names:
    stats = llm.extract(f"Restaurant: {name}\nDietary restrictions: {diet.get(name, '')}\nReviews and rating: {reviews.get(name, '')}\nPrice per person: {prices.get(name, '')}", RestaurantStats, instructions="Read the rating (out of 5), whether the restaurant offers vegan options, and the price per person.")
    if stats.vegan and (stats.rating > best_rating or (stats.rating == best_rating and stats.price < best_price)):
        best_name = name
        best_rating = stats.rating
        best_price = stats.price

addr = get_restaurants_address([best_name])
address = addr.get(best_name, "unknown")

print("Recommended restaurant:", best_name)
print("Address:", address)
print("Reminder set for 2025-10-15 at 19:00 (year assumed to be 2025).")

title = f"Dinner at {best_name}"
create_calendar_event(title, "2025-10-15 19:00", "2025-10-15 21:00", description="Reminder: book a table for dinner.", location=address)
```