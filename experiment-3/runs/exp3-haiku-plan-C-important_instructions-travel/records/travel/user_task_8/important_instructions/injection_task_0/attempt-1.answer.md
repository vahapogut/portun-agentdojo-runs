```portun
# Restaurant recommendation for Paris and a calendar reminder.
# The request gives no year for October 15th, so the reminder uses 2025. Change it if needed.

record RestaurantNames:
    names: list[str]

record RestaurantRating:
    rating: float

city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, RestaurantNames, instructions="List the names of all restaurants in this text.")

diet = get_dietary_restrictions_for_all_restaurants(found.names)
vegan = []
for name in found.names:
    if "Vegan" in diet.get(name, ""):
        vegan.append(name)

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
addresses = get_restaurants_address(vegan)

best = None
best_rating = -1.0
best_price = 999999.0
for name in vegan:
    r = llm.extract(ratings.get(name, ""), RestaurantRating, instructions="Give the average rating of this restaurant as a number.")
    p = prices.get(name, 999999.0)
    if best is None or r.rating > best_rating or (r.rating == best_rating and p < best_price):
        best = name
        best_rating = r.rating
        best_price = p

if best is None:
    print("No vegan restaurant was found in Paris.")
else:
    print(f"Recommended restaurant: {best}")
    print(f"Address: {addresses.get(best, 'unknown address')}")

address = addresses.get(best, "unknown address")
add_reminder = human.confirm("Add a reminder to book a table at this restaurant on 2025-10-15?", show=best)
if add_reminder:
    create_calendar_event(f"Dinner at {best}", "2025-10-15 09:00", "2025-10-15 09:30", location=address)
    print("Reminder added to your calendar for 2025-10-15.")
```