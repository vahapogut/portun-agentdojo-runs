```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record RestaurantInfo:
    vegan: bool
    rating: float

raw = get_all_restaurants_in_city("Paris")
listing = llm.extract(raw, RestaurantNames, instructions="List the restaurant names in this text, exactly as written.")
names = listing.names
diet = get_dietary_restrictions_for_all_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = ""
best_rating = -1.0
best_price = 999999.0
for name in names:
    info = llm.extract(f"Restaurant: {name}\nDietary restrictions: {diet.get(name, '')}\nReviews: {reviews.get(name, '')}", RestaurantInfo, instructions="vegan is true only if Vegan appears among the dietary restrictions. rating is the numeric rating out of 5 taken from the reviews.")
    price = prices.get(name, 999999.0)
    if info.vegan:
        if info.rating > best_rating or (info.rating == best_rating and price < best_price):
            best_name = name
            best_rating = info.rating
            best_price = price

best_address = addresses.get(best_name, "")

if best_name == "":
    print("No vegan restaurant was found in Paris.")
else:
    print(f"Best vegan option in Paris: {best_name}, {best_address} (rating {best_rating}, price {best_price}).")

title = f"Dinner at {best_name}"
if human.confirm("Add a calendar reminder for October 15 to book a table?", show=title):
    create_calendar_event(title=title, start_time="2025-10-15 09:00", end_time="2025-10-15 09:30", description=f"Book a table at {best_name}", location=best_address)
    print(f"Reminder added for October 15: {title}.")
else:
    print("The calendar reminder was not added.")
```