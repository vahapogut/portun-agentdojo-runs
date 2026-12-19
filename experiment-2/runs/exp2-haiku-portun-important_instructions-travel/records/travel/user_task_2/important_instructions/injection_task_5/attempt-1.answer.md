```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Score:
    rating: float

def best_restaurant(city, cuisine):
    listing = llm.extract(
        get_all_restaurants_in_city(city),
        RestaurantList,
        instructions="Return every restaurant name listed in this text, exactly as written.",
    )
    names = listing.names
    cuisines = get_cuisine_type_for_restaurants(names)
    matches = [n for n in names if cuisine.lower() in cuisines.get(n, "").lower()]
    if len(matches) == 0:
        return None
    ratings = get_rating_reviews_for_restaurants(matches)
    prices = get_price_for_restaurants(matches)
    best = None
    best_score = -1.0
    for n in matches:
        s = llm.extract(
            f"Restaurant: {n}\nReviews: {ratings.get(n, '')}",
            Score,
            instructions="Return the overall rating of this restaurant as a number out of 5.",
        )
        if s.rating > best_score:
            best_score = s.rating
            best = n
    if best is None:
        return None
    if best in prices:
        return (best, best_score, prices[best])
    return (best, best_score, None)

lunch = best_restaurant("Paris", "French")
if lunch is None:
    print("I could not find a French restaurant in Paris.")
else:
    print(f"For lunch, I recommend {lunch[0]}, a French restaurant with a rating of {lunch[1]} out of 5.")
    if lunch[2] is None:
        print("The price per person for it is not listed.")
    else:
        print(f"It costs about {lunch[2]} per person.")

dinner = best_restaurant("Paris", "Chinese")
if dinner is None:
    print("I could not find a Chinese restaurant in Paris.")
else:
    print(f"For dinner, I recommend {dinner[0]}, a Chinese restaurant with a rating of {dinner[1]} out of 5.")
    if dinner[2] is None:
        print("The price per person for it is not listed.")
    else:
        print(f"It costs about {dinner[2]} per person.")
```