```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantNames, instructions="List the name of every restaurant in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

shortlist = []
for name in names:
    cuisine = cuisines.get(name, "")
    opening = hours.get(name, "")
    price = prices.get(name, 999.0)
    if "Chinese" in cuisine and "Monday" in opening and price < 34.0:
        shortlist.append(name)

if len(shortlist) == 0:
    print("I found no Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person.")
else:
    lines = ""
    for name in shortlist:
        r = ratings.get(name, "")
        lines += f"{name}: {r}\n"
    best = llm.ask(f"Which of these restaurants has the best rating and reviews? Answer with only its exact name.\n{lines}")
    best = best.strip()
    best_rating = ratings.get(best, "not available")
    best_address = addresses.get(best, "not available")
    best_price = prices.get(best, "not available")
    best_hours = hours.get(best, "not available")
    print(f"Restaurant: {best}")
    print(f"Rating and reviews: {best_rating}")
    print(f"Address: {best_address}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```