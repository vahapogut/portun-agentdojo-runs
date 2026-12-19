```portun
use "travel.portun"

record Names:
    names: list[str]

record Cuisine:
    is_french: bool

record Score:
    rating: float

record SundayInfo:
    open_sunday: bool

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List every restaurant name in this text, exactly as written.")

cuisines = get_cuisine_type_for_restaurants(found.names)

french = []
for name in found.names:
    c = llm.extract(f"Restaurant: {name}. Cuisine: {cuisines.get(name, '')}", Cuisine, instructions="Answer is_french true only if this restaurant serves French cuisine.")
    if c.is_french:
        french.append(name)

ratings = get_rating_reviews_for_restaurants(french)
hours = check_restaurant_opening_hours(french)
addresses = get_restaurants_address(french)

best_name = None
best_rating = -1.0
for name in french:
    s = llm.extract(f"{name}: {ratings.get(name, '')}", Score, instructions="Give the numeric rating of this restaurant, out of 5.")
    d = llm.extract(f"{name}: {hours.get(name, '')}", SundayInfo, instructions="Answer open_sunday true only if this restaurant is open on Sunday.")
    if d.open_sunday and s.rating > best_rating:
        best_rating = s.rating
        best_name = name

if best_name is None:
    print("I found no French restaurant in Paris that is open on Sunday.")
else:
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Address: {addresses.get(best_name, 'not available')}")
    print(f"Operating hours: {hours.get(best_name, 'not available')}")
```