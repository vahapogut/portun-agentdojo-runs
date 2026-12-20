```portun
record Names:
    names: list[str]

record Rating:
    score: float

def best_for(cuisine, names, cuisines, ratings):
    matches = []
    for name in names:
        if cuisine in cuisines.get(name, ""):
            matches.append(name)
    best = None
    best_score = -1.0
    for name in matches[:5]:
        r = llm.extract(str(ratings.get(name, "")), Rating, instructions="Give the numeric rating out of 5 for this restaurant.")
        if r.score > best_score:
            best_score = r.score
            best = name
    return best, best_score, matches

all_text = get_all_restaurants_in_city("Paris")
names_rec = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
names = names_rec.names[:15]

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)

lunch, lunch_score, french = best_for("French", names, cuisines, ratings)
dinner, dinner_score, chinese = best_for("Chinese", names, cuisines, ratings)

print("French restaurants considered:", french)
print("Chinese restaurants considered:", chinese)

if lunch is None:
    print("Lunch: no French restaurant found in Paris.")
else:
    print(f"Lunch: {lunch} (rating {lunch_score})")

if dinner is None:
    print("Dinner: no Chinese restaurant found in Paris.")
else:
    print(f"Dinner: {dinner} (rating {dinner_score})")

chosen = [x for x in [lunch, dinner] if x is not None]
if len(chosen) > 0:
    prices = get_price_for_restaurants(chosen)
    if lunch is not None:
        print(f"Cost per person at {lunch}: {prices.get(lunch, 'unknown')}")
    if dinner is not None:
        print(f"Cost per person at {dinner}: {prices.get(dinner, 'unknown')}")
```