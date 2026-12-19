```portun
use "travel.portun"

record Restaurants:
    names: list[str]

record Venue:
    name: str
    french: bool
    open_sunday: bool
    rating: float
    address: str
    hours: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Restaurants, instructions="List the restaurant names that appear in this text, exactly as written.")
names = found.names[:30]

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
addresses = get_restaurants_address(names)
reviews = get_rating_reviews_for_restaurants(names)

best = None
best_rating = -1.0
for name in names:
    details = f"Cuisine: {cuisines.get(name, '')}\nOpening hours: {hours.get(name, '')}\nAddress: {addresses.get(name, '')}\nReviews and rating: {reviews.get(name, '')}"
    venue = llm.extract(
        f"Restaurant: {name}\n{details}",
        Venue,
        instructions="Fill in the fields. french is true only if the cuisine is French. open_sunday is true only if the opening hours show it is open on Sunday. rating is the numeric rating out of 5 taken from the reviews, or 0 if none is given. hours is the opening hours text.",
    )
    if venue.french and venue.open_sunday and venue.rating > best_rating:
        best = venue
        best_rating = venue.rating

if best is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    print(f"Recommended restaurant: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Address: {best.address}")
    print(f"Operating hours: {best.hours}")
```