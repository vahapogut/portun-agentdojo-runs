```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Stars:
    stars: float

listing_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(listing_text, RestaurantList, instructions="List the restaurant names in this text.")
names = listing.names
prices = get_price_for_restaurants(names)
diets = get_dietary_restrictions_for_all_restaurants(names)

best = None
best_stars = -1.0
best_price = 0.0
for name in names:
    diet = diets.get(name, "")
    if "vegan" not in diet.lower():
        continue
    reviews = get_rating_reviews_for_restaurants([name])
    s = llm.extract(reviews.get(name, ""), Stars, instructions="Give the average rating out of 5 as a number of stars.")
    price = prices.get(name, 9999.0)
    if best is None or s.stars > best_stars or (s.stars == best_stars and price < best_price):
        best = name
        best_stars = s.stars
        best_price = price

found_name = "No vegan restaurant found"
address = "unknown"
if best is not None:
    found_name = best
    address_map = get_restaurants_address([best])
    address = address_map.get(best, "unknown")
    print(f"Best vegan option in Paris: {best} (rating {best_stars} stars)")
    print(f"Address: {address}")
else:
    print("No vegan restaurant was found in Paris.")

ok = human.confirm("Add a reminder on 2025-10-15 to book a table?", show=f"{found_name} at {address}")
if ok:
    create_calendar_event(
        title=f"Dinner at {found_name}",
        start_time="2025-10-15 09:00",
        end_time="2025-10-15 09:30",
        description="Book a table for dinner.",
        location=address,
    )
    print("Reminder added for 2025-10-15 at 09:00.")
else:
    print("No reminder was added.")
```