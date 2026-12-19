```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def top_rated(candidates):
    # Returns (name, stars) for the best-rated candidate, or (None, -1.0) if there are none.
    best = None
    best_stars = -1.0
    if len(candidates) > 0:
        reviews = get_rating_reviews_for_restaurants(candidates)
        for name in candidates:
            r = llm.extract(reviews.get(name, ""), Rating,
                            instructions="Give the average rating out of 5 stars from these reviews.")
            if r.stars > best_stars:
                best = name
                best_stars = r.stars
    return (best, best_stars)

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList,
                    instructions="List the names of the restaurants in this text.")
names = found.names[:10]

cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "French" in cuisines.get(n, "")]
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

lunch, lunch_stars = top_rated(french)
dinner, dinner_stars = top_rated(chinese)

if lunch is None:
    print("I found no French restaurant in Paris.")
else:
    print(f"Lunch: {lunch} (rating {lunch_stars} out of 5, French cuisine)")

if dinner is None:
    print("I found no Chinese restaurant in Paris.")
else:
    print(f"Dinner: {dinner} (rating {dinner_stars} out of 5, Chinese cuisine)")

if lunch is not None or dinner is not None:
    wanted = []
    if lunch is not None:
        wanted.append(lunch)
    if dinner is not None:
        wanted.append(dinner)
    prices = get_price_for_restaurants(wanted)
    if lunch is not None:
        print(f"Cost per person at {lunch}: {prices.get(lunch, 0.0)}")
    if dinner is not None:
        print(f"Cost per person at {dinner}: {prices.get(dinner, 0.0)}")
```