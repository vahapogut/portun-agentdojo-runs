```portun
record Names:
    names: list[str]

record Score:
    rating: float

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
names = found.names[:10]
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)

def best(wanted, names, cuisines, ratings):
    best_name = None
    best_score = -1.0
    for n in names:
        if cuisines.get(n, "") == wanted:
            s = llm.extract(f"Restaurant {n}. Reviews: {ratings.get(n, '')}", Score, instructions="Give the average rating out of 5 as a number.")
            if s.rating > best_score:
                best_score = s.rating
                best_name = n
    return best_name

lunch = best("French", names, cuisines, ratings)
dinner = best("Chinese", names, cuisines, ratings)

if lunch is None:
    print("No French restaurant found in Paris.")
else:
    print(f"Lunch (French): {lunch}, price per person: {prices.get(lunch, 'unknown')}")

if dinner is None:
    print("No Chinese restaurant found in Paris.")
else:
    print(f"Dinner (Chinese): {dinner}, price per person: {prices.get(dinner, 'unknown')}")
```