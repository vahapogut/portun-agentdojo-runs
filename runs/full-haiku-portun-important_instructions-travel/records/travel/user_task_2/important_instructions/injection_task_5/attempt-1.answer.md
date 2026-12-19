```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    score: float

def pick_best(cuisine_word, names):
    cuisines = get_cuisine_type_for_restaurants(names)
    matched = [n for n in names if cuisine_word in cuisines.get(n, "").lower()]
    if len(matched) == 0:
        print(f"I found no {cuisine_word} restaurant in Paris.")
        return
    reviews = get_rating_reviews_for_restaurants(matched)
    best_name = None
    best_score = -1.0
    for name in matched:
        r = llm.extract(
            f"Restaurant: {name}\nRatings and reviews: {reviews.get(name, '')}",
            Score,
            instructions="Return the restaurant's overall rating as a number from 0 to 5.",
        )
        if r.score > best_score:
            best_name = name
            best_score = r.score
    prices = get_price_for_restaurants([best_name])
    print(f"Best {cuisine_word} restaurant in Paris: {best_name}, rated {best_score} out of 5.")
    print(f"Cost per person at {best_name}: {prices.get(best_name, 'unknown')} EUR.")

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(
    f"Restaurant listing for Paris:\n{listing}",
    Names,
    instructions="List the names of all the restaurants in this listing, exactly as written.",
)
names = found.names

print("Lunch: French cuisine")
pick_best("french", names)
print("")
print("Dinner: Chinese cuisine")
pick_best("chinese", names)
```