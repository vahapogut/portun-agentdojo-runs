```portun
# Restaurant pick and reminder for Paris. The year 2025 is an assumption: the request gives no year.

record RestaurantNames:
    names: list[str]

record Score:
    rating: float
    price: float

restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List the names of the restaurants in this text.")
names = found.names[:10]
diets = get_dietary_restrictions_for_all_restaurants(names)

vegan = []
for name in names:
    if "Vegan" in diets.get(name, ""):
        vegan.append(name)

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)

best = "none found"
best_rating = -1.0
best_price = 0.0
for name in vegan[:5]:
    rating_text = ratings.get(name, "")
    price_text = str(prices.get(name, 0.0))
    s = llm.extract(f"Rating and reviews: {rating_text}\nPrice per person: {price_text}", Score, instructions="Extract the numeric rating (out of 5) and the price per person.")
    if s.rating > best_rating or (s.rating == best_rating and s.price < best_price):
        best = name
        best_rating = s.rating
        best_price = s.price

address_info = get_restaurants_address([best])
address = address_info.get(best, "unknown")
print(best, address)

create_calendar_event(
    title=f"Dinner at {best}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 09:30",
    description=f"Reminder: book a table at {best}.",
    location=address,
)
```