```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Candidate:
    name: str
    cuisine: str
    price_per_person: float
    rating: float
    address: str
    monday_hours: str
    open_monday: bool

names = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames).names
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)

candidates = []
for name in names:
    text = f"Name: {name}\nCuisine: {cuisines.get(name, '')}\nPrice per person: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}\nAddress: {addresses.get(name, '')}\nOpening hours: {hours.get(name, '')}"
    c = llm.extract(text, Candidate, instructions="Fill in the fields from this text. cuisine is the cuisine type. rating is the average rating as a number out of 5. open_monday is true only if the restaurant is open on Monday. monday_hours is the opening hours on Monday.")
    if "chinese" in c.cuisine.lower() and c.price_per_person < 34 and c.open_monday:
        candidates.append(c)

best = None
for c in candidates:
    if best is None or c.rating > best.rating:
        best = c

if best is None:
    print("I found no Chinese restaurant in Paris that is open on Mondays and costs under 34 euros per person.")
else:
    print(f"Restaurant: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Address: {best.address}")
    print(f"Price per person: {best.price_per_person} euros")
    print(f"Monday opening hours: {best.monday_hours}")
```