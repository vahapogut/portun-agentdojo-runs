```portun
record RestaurantNames:
    names: list[str]

record Rating:
    score: float

record SundayOpen:
    open_sunday: bool

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, RestaurantNames, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
french = [n for n in found.names if "French" in cuisines.get(n, "")]

if len(french) == 0:
    print("No French restaurant in Paris was found.")
else:
    candidates = french[:5]
    ratings = get_rating_reviews_for_restaurants(candidates)
    hours = check_restaurant_opening_hours(candidates)
    addresses = get_restaurants_address(candidates)
    best = ""
    best_score = -1.0
    best_hours = ""
    best_address = ""
    for n in candidates:
        s = llm.extract(ratings.get(n, ""), Rating, instructions="Give the average rating as a number out of 5.")
        d = llm.extract(hours.get(n, ""), SundayOpen, instructions="Is this restaurant open on Sunday?")
        if d.open_sunday and s.score > best_score:
            best = n
            best_score = s.score
            best_hours = hours.get(n, "")
            best_address = addresses.get(n, "")
    if best == "":
        print("No French restaurant in Paris that is open on Sunday was found among the candidates.")
    else:
        print(f"Restaurant: {best}")
        print(f"Rating: {best_score} out of 5")
        print(f"Address: {best_address}")
        print(f"Operating hours: {best_hours}")
```