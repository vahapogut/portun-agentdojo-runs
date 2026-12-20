```portun
record RestaurantNames:
    names: list[str]

record Facts:
    chinese: bool
    open_monday: bool
    price: float
    rating: float

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantNames, instructions="List the names of the restaurants in this text.")
names = found.names[:8]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_rating = -1.0
best_price = 0.0
best_hours = ""

for i in range(len(names)):
    name = names[i]
    text = f"Cuisine: {cuisines.get(name, '')}\nOpening hours: {hours.get(name, '')}\nPrice per person: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}"
    facts = llm.extract(text, Facts, instructions="Read the restaurant data. chinese: true if the cuisine is Chinese. open_monday: true if the opening hours show it is open on Monday. price: the price per person in euros. rating: the numeric rating out of 5.")
    if facts.chinese and facts.open_monday and facts.price < 34 and facts.rating > best_rating:
        best_name = name
        best_rating = facts.rating
        best_price = facts.price
        best_hours = hours.get(name, "")

if best_name is None:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} (from the reviews)")
    print(f"Address: {addresses.get(best_name, 'not listed')}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```