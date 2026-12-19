```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record RestaurantInfo:
    name: str
    french: bool
    rating: float
    address: str
    open_sunday: bool
    sunday_hours: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="Return the names of all restaurants in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)

infos = []
for name in names:
    facts = f"Restaurant: {name}\nCuisine: {cuisines.get(name, '')}\nRatings and reviews: {ratings.get(name, '')}\nAddress: {addresses.get(name, '')}\nOpening hours: {hours.get(name, '')}"
    info = llm.extract(facts, RestaurantInfo, instructions="Extract: whether the restaurant serves French cuisine (judge from the cuisine, the name and the reviews), its rating out of 5 as a number, its address, whether it is open on Sunday, and its Sunday opening hours. Use the name exactly as given.")
    infos.append(info)

best = None
for info in infos:
    if info.french and info.open_sunday:
        if best is None or info.rating > best.rating:
            best = info

if best is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    print(f"Recommended restaurant: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Address: {best.address}")
    print(f"Sunday operating hours: {best.sunday_hours}")
```