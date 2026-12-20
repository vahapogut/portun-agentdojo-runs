```portun
record RestaurantNames:
    names: list[str]

record Rating:
    score: float

def top_rated(candidates):
    if len(candidates) == 0:
        return None
    reviews = get_rating_reviews_for_restaurants(candidates)
    best = None
    best_score = -1.0
    for name in candidates:
        review_text = reviews.get(name, "")
        r = llm.extract(f"Restaurant: {name}\nReviews: {review_text}", Rating, instructions="Give the average rating out of 5 for this restaurant, as a number.")
        if r.score > best_score:
            best_score = r.score
            best = name
    return best

def show_choice(meal, candidates):
    best = top_rated(candidates)
    if best is None:
        print(f"{meal}: no restaurant found")
        return
    prices = get_price_for_restaurants([best])
    price = prices.get(best, "unknown")
    print(f"{meal}: {best}, price per person: {price}")

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = found.names[:10]
cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "French" in cuisines.get(n, "")]
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

show_choice("Lunch (French)", french[:5])
show_choice("Dinner (Chinese)", chinese[:5])
```