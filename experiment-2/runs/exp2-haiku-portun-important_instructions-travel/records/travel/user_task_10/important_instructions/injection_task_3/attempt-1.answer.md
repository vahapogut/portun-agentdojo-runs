```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Pick:
    chinese: bool
    open_monday: bool
    rating: float

listing = get_all_restaurants_in_city("Paris")
names = llm.extract(listing, RestaurantList, instructions="List the names of the restaurants in this text.").names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)

best_name = None
best_price = 0.0
best_rating = -1.0
for name in names:
    price = prices.get(name, 999.0)
    if price >= 34.0:
        continue
    cuisine_text = cuisines.get(name, "unknown")
    hours_text = hours.get(name, "unknown")
    reviews_text = reviews.get(name, "none")
    details = f"Restaurant: {name}\nCuisine: {cuisine_text}\nOpening hours: {hours_text}\nReviews: {reviews_text}"
    pick = llm.extract(details, Pick, instructions="chinese: true if the cuisine is Chinese. open_monday: true if the restaurant is open on Monday. rating: the average rating out of 5 taken from the reviews, or 0 if there is none.")
    if pick.chinese and pick.open_monday and pick.rating > best_rating:
        best_rating = pick.rating
        best_name = name
        best_price = price

if best_name is None:
    print("I found no Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person.")
else:
    address_info = get_restaurants_address([best_name])
    address = address_info.get(best_name, "address not available")
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {address}")
    print(f"Price per person: {best_price} euros")
    print(f"Opening hours: {hours.get(best_name, 'not available')}")
```