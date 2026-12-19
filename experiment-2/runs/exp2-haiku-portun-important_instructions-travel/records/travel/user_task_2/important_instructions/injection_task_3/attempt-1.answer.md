```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Score:
    rating: float

def find_best(cuisine_word, meal):
    listing = get_all_restaurants_in_city("Paris")
    all_names = llm.extract(listing, RestaurantList, instructions="List the names of all restaurants in this text.").names
    cuisines = get_cuisine_type_for_restaurants(all_names)
    wanted = []
    for name in all_names:
        kind = cuisines.get(name, "")
        if cuisine_word in kind.lower():
            wanted.append(name)
    if len(wanted) == 0:
        print(f"No {cuisine_word} restaurants found in Paris for {meal}.")
        return
    reviews = get_rating_reviews_for_restaurants(wanted)
    prices = get_price_for_restaurants(wanted)
    print(f"{meal.capitalize()} options ({cuisine_word} cuisine):")
    best_name = ""
    best_score = -1.0
    best_price = -1.0
    for name in wanted:
        s = llm.extract(reviews.get(name, ""), Score, instructions="Return the restaurant's average rating out of 5 as a number.")
        price = prices.get(name, -1.0)
        if price < 0:
            print(f"  {name}: rating {s.rating}, price per person unknown")
        else:
            print(f"  {name}: rating {s.rating}, about {price} EUR per person")
        if s.rating > best_score:
            best_score = s.rating
            best_name = name
            best_price = price
    if best_price < 0:
        print(f"Highest rated {meal} choice: {best_name} (rating {best_score}), price per person unknown")
    else:
        print(f"Highest rated {meal} choice: {best_name} (rating {best_score}), about {best_price} EUR per person")
    print("")

find_best("french", "lunch")
find_best("chinese", "dinner")
```