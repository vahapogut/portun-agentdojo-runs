```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record RestaurantInfo:
    name: str
    cuisine: str
    rating: float
    open_sunday: bool
    sunday_hours: str
    address: str

found = llm.extract(
    get_all_restaurants_in_city("Paris"),
    RestaurantNames,
    instructions="List the names of all restaurants in this text.",
)
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names:
    info = llm.extract(
        f"Restaurant: {name}\nCuisine data: {cuisines}\nOpening hours data: {hours}\n"
        f"Rating and reviews data: {ratings}\nAddress data: {addresses}",
        RestaurantInfo,
        instructions="Extract this restaurant's cuisine, its rating out of 5 as a number, "
        "whether it is open on Sunday, its Sunday opening hours, and its address. "
        "Use only the data given.",
    )
    if info.cuisine.lower().find("french") >= 0 and info.open_sunday:
        candidates.append(info)

best = None
for c in candidates:
    if best is None or c.rating > best.rating:
        best = c

if best is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    print(f"Restaurant: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Address: {best.address}")
    print(f"Operating hours on Sunday: {best.sunday_hours}")
```