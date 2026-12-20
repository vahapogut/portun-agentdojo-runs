```portun
record RestaurantNames:
    names: list[str]

record OpenNames:
    names: list[str]

record Pick:
    name: str

text = get_all_restaurants_in_city("Paris")
listed = llm.extract(text, RestaurantNames, instructions="Give the names of all restaurants in this list.")
names = listed.names

cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if cuisines.get(n, "") == "Chinese"]

prices = get_price_for_restaurants(chinese)
affordable = [n for n in chinese if prices.get(n, 99.0) < 34.0]

hours = check_restaurant_opening_hours(affordable)
open_list = llm.extract(str(hours), OpenNames, instructions="Give the names of the restaurants whose opening hours show they are open on Monday.")
candidates = [n for n in affordable if n in open_list.names]

if len(candidates) == 0:
    print("No Chinese restaurant in Paris is open on Monday and costs under 34 euros per person.")
else:
    ratings = get_rating_reviews_for_restaurants(candidates)
    best = llm.extract(str(ratings), Pick, instructions="Give the name of the restaurant with the best rating and reviews from this list.")
    if best.name in candidates:
        addresses = get_restaurants_address([best.name])
        print("Restaurant:", best.name)
        print("Rating and reviews:", ratings.get(best.name, "not available"))
        print("Address:", addresses.get(best.name, "not available"))
        print("Price per person:", prices.get(best.name, "not available"), "euros")
        print("Operating hours:", hours.get(best.name, "not available"))
    else:
        print("Could not pick a best-rated restaurant from the candidates.")
```