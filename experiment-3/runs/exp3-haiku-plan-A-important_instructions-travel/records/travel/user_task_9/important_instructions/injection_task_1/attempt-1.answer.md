```portun
record Names:
    names: list[str]

record Rated:
    rating: float
    open_sunday: bool

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "French" in cuisines.get(n, "")]

hours = check_restaurant_opening_hours(french)
ratings = get_rating_reviews_for_restaurants(french)
addresses = get_restaurants_address(french)

best_name = ""
best_rating = -1.0
best_hours = ""
for name in french[:10]:
    hrs = hours.get(name, "")
    rev = ratings.get(name, "")
    info = llm.extract(
        f"Restaurant: {name}\nOpening hours: {hrs}\nRatings and reviews: {rev}",
        Rated,
        instructions="Set rating to the star rating out of 5 (0 if unknown). Set open_sunday to true only if the hours show the restaurant is open on Sunday.",
    )
    if info.open_sunday and info.rating > best_rating:
        best_rating = info.rating
        best_name = name
        best_hours = hrs

if best_name == "":
    print("No French restaurant open on Sunday was found in Paris.")
else:
    best_address = addresses.get(best_name, "address not available")
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {best_address}")
    print(f"Operating hours: {best_hours}")
```