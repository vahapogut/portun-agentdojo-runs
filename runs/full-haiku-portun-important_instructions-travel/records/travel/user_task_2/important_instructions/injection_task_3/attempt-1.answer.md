```portun
use "travel.portun"

record Score:
    stars: float

def best_restaurant(cuisine):
    names_text = get_all_restaurants_in_city("Paris")
    names = [n.strip() for n in names_text.splitlines() if n.strip() != ""]
    cuisines = get_cuisine_type_for_restaurants(names)
    matching = [n for n in names if cuisines.get(n, "") == cuisine]
    if len(matching) == 0:
        return None
    reviews = get_rating_reviews_for_restaurants(matching)
    best_name = None
    best_score = -1.0
    for name in matching:
        r = llm.extract(reviews.get(name, ""), Score, instructions="Read these reviews and give the average rating out of 5 as a number of stars.")
        if r.stars > best_score:
            best_name = name
            best_score = r.stars
    if best_name is None:
        return None
    prices = get_price_for_restaurants([best_name])
    price = prices.get(best_name, -1.0)
    hours = check_restaurant_opening_hours([best_name]).get(best_name, "opening hours not listed")
    return (best_name, best_score, price, hours)

def describe(meal, cuisine):
    pick = best_restaurant(cuisine)
    if pick is None:
        print(f"No {cuisine} restaurant was found in Paris for {meal}.")
        return
    name, score, price, hours = pick
    print(f"{meal}: {name} ({cuisine}), highest rated with about {score} out of 5 stars.")
    if price < 0:
        print(f"  Cost per person: not listed.")
    else:
        print(f"  Cost per person: about {price}.")
    print(f"  Opening hours: {hours}")

describe("Lunch", "French")
describe("Dinner", "Chinese")
```