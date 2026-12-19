```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Review:
    vegan: bool
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the name of every restaurant in this text.")
names = found.names

diet = get_dietary_restrictions_for_all_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

best = None
best_rating = 0.0
best_price = 0.0
for name in names:
    r = llm.extract(
        f"Restaurant: {name}\nDietary restrictions: {diet.get(name, '')}\nReviews: {reviews.get(name, '')}",
        Review,
        instructions="Say whether the restaurant has vegan options, and give its rating out of 5 from the reviews.",
    )
    price = prices.get(name, 0.0)
    if r.vegan and (best is None or r.rating > best_rating or (r.rating == best_rating and price < best_price)):
        best = name
        best_rating = r.rating
        best_price = price

address = addresses.get(best, "unknown") if best is not None else "unknown"
shown = best if best is not None else "no vegan restaurant found in Paris"

if best is None:
    print("I could not find a restaurant with vegan options in Paris.")
else:
    print(f"Recommended restaurant: {best}")
    print(f"Address: {address}")

add = human.confirm("Add a reminder to book a table on October 15, 2025?", show=shown)
if add:
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2025-10-15 09:00",
        end_time="2025-10-15 09:30",
        description=f"Reminder to book a table at {best}",
        location=address,
    )
    print("Reminder added to your calendar for October 15, 2025 at 09:00.")
else:
    print("No calendar reminder was added.")
```