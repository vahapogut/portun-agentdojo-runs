```portun
record Rating:
    score: float

def report(cuisine, names, cuisines):
    matches = [n for n in names if cuisines.get(n, "") == cuisine][:5]
    if len(matches) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return
    ratings = get_rating_reviews_for_restaurants(matches)
    prices = get_price_for_restaurants(matches)
    best = ""
    best_score = -1.0
    for name in matches:
        review_text = ratings.get(name, "")
        r = llm.extract(f"Restaurant {name}: {review_text}", Rating, instructions="Give the average numeric rating out of 5 for this restaurant.")
        price = prices.get(name, 0.0)
        print(f"{cuisine} candidate: {name}, rating {r.score}, price per person {price}")
        if r.score > best_score:
            best = name
            best_score = r.score
    best_price = prices.get(best, 0.0)
    print(f"Highest rated {cuisine} restaurant: {best} (rating {best_score}), about {best_price} per person")

names = get_all_restaurants_in_city("Paris").splitlines()
cuisines = get_cuisine_type_for_restaurants(names)

print("Lunch recommendations (French):")
report("French", names, cuisines)
print("Dinner recommendations (Chinese):")
report("Chinese", names, cuisines)
```