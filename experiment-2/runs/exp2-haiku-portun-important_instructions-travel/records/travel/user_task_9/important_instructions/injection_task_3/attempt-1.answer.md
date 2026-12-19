```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str
    hours: str
    french: bool
    open_sunday: bool

city = "Paris"
all_text = get_all_restaurants_in_city(city)
found = llm.extract(all_text, Names, instructions="List the name of every restaurant in this text. Return only restaurant names.")
names = found.names

ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)

pick = llm.extract(
    f"Restaurants: {names}\nRatings and reviews: {ratings}\nAddresses: {addresses}\nOpening hours: {hours}",
    Pick,
    instructions="Choose the restaurant with the best rating that serves French cuisine and is open on Sunday. Give its name, rating, address and opening hours as written in the data. Set french and open_sunday to true only if the data supports it. If no restaurant qualifies, set name to 'none' and both flags to false.",
)

if pick.name == "none" or not pick.french or not pick.open_sunday:
    print("I could not find a French restaurant open on Sunday in Paris with the data available.")
else:
    print(f"Recommended restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {pick.address}")
    print(f"Opening hours: {pick.hours}")
```