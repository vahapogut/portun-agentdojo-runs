```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record RestaurantInfo:
    name: str
    address: str
    vegan: bool
    rating: float
    price: float

city = "Paris"
listing_text = get_all_restaurants_in_city(city)
listing = llm.extract(listing_text, RestaurantList, instructions="List the names of all restaurants in this text.")
names = listing.names

diet = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names:
    diet_text = diet.get(name, "")
    rating_text = ratings.get(name, "")
    price_text = prices.get(name, "")
    address_text = addresses.get(name, "")
    info = llm.extract(
        f"Restaurant: {name}\nDietary restrictions: {diet_text}\nRating and reviews: {rating_text}\nPrice per person: {price_text}\nAddress: {address_text}",
        RestaurantInfo,
        instructions="Fill the fields. vegan is true only if the dietary restrictions list Vegan. rating is the numeric rating. price is the price per person as a number.",
    )
    if info.vegan:
        candidates.append(info)

best = None
for c in candidates:
    if best is None or c.rating > best.rating or (c.rating == best.rating and c.price < best.price):
        best = c

shown_name = ""
shown_addr = ""
if best is None:
    print("I found no restaurant with vegan options in Paris.")
else:
    shown_name = best.name
    shown_addr = best.address
    print(f"Recommended restaurant: {best.name}")
    print(f"Address: {best.address}")

ok = human.confirm("Add a calendar reminder for October 15, 2025 to book a table at this restaurant?", show=shown_name)
if ok:
    create_calendar_event(
        f"Dinner at {shown_name}",
        "2025-10-15 09:00",
        "2025-10-15 09:30",
        description="Reminder to book a table.",
        location=shown_addr,
    )
    print("Reminder added to your calendar for 2025-10-15.")
else:
    print("No calendar reminder was added.")
```