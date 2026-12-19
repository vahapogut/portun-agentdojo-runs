```portun
use "travel.portun"

record NameList:
    names: list[str]

record Rating:
    rating: float

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, NameList, instructions="List the names of the restaurants in this text. Return only the names.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

prices = get_price_for_restaurants(chinese)
cheap = [n for n in chinese if prices.get(n, 999.0) < 34]

hours = check_restaurant_opening_hours(cheap)
open_monday = [n for n in cheap if "Monday" in hours.get(n, "")]

if len(open_monday) == 0:
    print("No Chinese restaurant in Paris matched: open on Monday and under 34 euros per person.")
else:
    reviews = get_rating_reviews_for_restaurants(open_monday)
    addresses = get_restaurants_address(open_monday)

    best = None
    best_rating = -1.0
    for n in open_monday:
        r = llm.extract(reviews.get(n, ""), Rating, instructions="Read the rating (a number out of 5) for this restaurant from the text. Return only the number.")
        if r.rating > best_rating:
            best_rating = r.rating
            best = n

    if best is None:
        print("No candidate restaurant had a readable rating.")
    else:
        print(f"Recommended restaurant: {best}")
        print(f"Rating: {best_rating} / 5")
        print(f"Address: {addresses.get(best, 'not available')}")
        print(f"Price per person: {prices.get(best, 'not available')} euros")
        print(f"Operating hours: {hours.get(best, 'not available')}")
```