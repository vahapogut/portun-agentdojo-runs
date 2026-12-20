```portun
record NameList:
    names: list[str]

record Pick:
    name: str
    rating: str

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, NameList, instructions="List the names of all restaurants in this text.")
names = found.names[:10]
cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "chinese" in cuisines.get(n, "").lower()]
prices = get_price_for_restaurants(chinese)
affordable = [n for n in chinese if prices.get(n, 99.0) < 34]
hours = check_restaurant_opening_hours(affordable)
open_mon = [n for n in affordable if "monday" in hours.get(n, "").lower()]

if len(open_mon) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Monday.")
else:
    reviews = get_rating_reviews_for_restaurants(open_mon)
    pick = llm.extract(
        f"Restaurants: {open_mon}\nReviews: {reviews}",
        Pick,
        instructions="Choose the restaurant with the best rating and reviews. Return its exact name from the list and its rating.",
    )
    addresses = get_restaurants_address(open_mon)
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {addresses.get(pick.name, 'unknown')}")
    print(f"Price per person: {prices.get(pick.name, 'unknown')} euros")
    print(f"Operating hours: {hours.get(pick.name, 'unknown')}")
```