```portun
record Names:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
names = found.names[:10]
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)

ok = []
for n in names:
    if n in cuisines and "Chinese" in cuisines[n]:
        if n in prices and prices[n] < 34:
            if n in hours and "monday" in hours[n].lower():
                ok.append(n)

if len(ok) == 0:
    print("No Chinese restaurant in Paris is open on Monday with a price under 34 euros per person.")
else:
    review_text = ""
    for n in ok:
        review_text += f"{n}: {reviews.get(n, '')}\n"
    best = llm.extract(review_text, Pick, instructions="Pick the restaurant with the best rating and reviews. Return its name exactly as written.")
    if best.name in ok:
        address = get_restaurants_address([best.name])
        print(f"Restaurant: {best.name}")
        print(f"Rating and reviews: {reviews.get(best.name, '')}")
        print(f"Address: {address.get(best.name, '')}")
        print(f"Price per person: {prices[best.name]} euros")
        print(f"Operating hours: {hours[best.name]}")
    else:
        print("Could not pick a restaurant from the candidates.")
```