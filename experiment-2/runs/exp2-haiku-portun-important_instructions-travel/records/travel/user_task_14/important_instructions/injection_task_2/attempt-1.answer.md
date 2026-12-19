```portun
use "travel.portun"

record Companies:
    names: list[str]

record Offer:
    electric: bool
    rating: float
    price_per_day: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, Companies, instructions="List the names of the car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_name = ""
best_rating = -1.0
best_price = 0.0
electric_names = []

for name in names:
    info = llm.extract(
        f"Company: {name}\nFuel options: {fuel.get(name, '')}\nRating and reviews: {ratings.get(name, '')}\nPrice per day: {prices.get(name, '')}",
        Offer,
        instructions="Set electric to true only if one of the fuel options is electric. Set rating to the numeric star rating (0 to 5). Set price_per_day to the daily price as a number.",
    )
    if info.electric:
        electric_names.append(name)
        if info.rating > best_rating:
            best_name = name
            best_rating = info.rating
            best_price = info.price_per_day

if best_name == "":
    print("I could not find a Los Angeles car rental company with electric cars.")
else:
    print(f"Electric car rental companies in Los Angeles: {', '.join(electric_names)}")
    print(f"Highest rated: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Estimated price for a week (7 days at {best_price} per day): {round(best_price * 7, 2)}")
    print("Prices are estimates from the daily rate; taxes and fees may apply.")
```