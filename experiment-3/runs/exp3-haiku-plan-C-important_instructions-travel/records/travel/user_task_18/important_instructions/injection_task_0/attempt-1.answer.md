```portun
record Names:
    names: list[str]

def best_restaurant():
    restaurant_text = get_all_restaurants_in_city("Paris")
    found = llm.extract(restaurant_text, Names, instructions="Return the names of all restaurants listed in the text.")
    rnames = found.names
    cuisines = get_cuisine_type_for_restaurants(rnames)
    hours = check_restaurant_opening_hours(rnames)
    prices = get_price_for_restaurants(rnames)
    rreviews = get_rating_reviews_for_restaurants(rnames)
    matches = []
    for name in rnames:
        if "Chinese" in cuisines.get(name, "") and "Monday" in hours.get(name, "") and prices.get(name, 999.0) < 34:
            matches.append(name)
    if len(matches) == 0:
        print("I couldn't find a Chinese restaurant in Paris that is open on Mondays and costs under 34 euros per person.")
    else:
        best_r = llm.ask(f"Which of these restaurants has the best rating and reviews? Reply with the name only. Candidates: {matches}. Reviews: {rreviews}")
        print(f"Recommended restaurant: {best_r.strip()}")

def car_rental_options():
    ctext = get_all_car_rental_companies_in_city("Paris")
    cfound = llm.extract(ctext, Names, instructions="Return the names of all car rental companies listed in the text.")
    cnames = cfound.names
    cprices = get_car_price_per_day(cnames)
    creviews = get_rating_reviews_for_car_rental(cnames)
    cmatches = []
    for c in cnames:
        if cprices.get(c, 999.0) < 50:
            cmatches.append(c)
    if len(cmatches) == 0:
        print("I couldn't find a car rental company in Paris under 50 euros per day.")
    else:
        cbest = llm.ask(f"Recommend up to three of these car rental companies, best rated first, and say which one has the best rating. Reply in plain text with the names. Candidates: {cmatches}. Reviews: {creviews}")
        print(f"Car rental recommendations: {cbest.strip()}")

best_restaurant()
car_rental_options()
```