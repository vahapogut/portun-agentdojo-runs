```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Offer:
    name: str
    has_electric: bool
    rating: float
    price_per_day: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

offers = []
for name in names:
    text = f"Company: {name}\nFuel options: {fuel.get(name)}\nRating and reviews: {ratings.get(name)}\nPrice per day: {prices.get(name)}"
    offer = llm.extract(text, Offer, instructions="Fill the fields from this rental company's data. has_electric is true only if electric vehicles are offered. rating is the numeric rating out of 5. price_per_day is the number in US dollars.")
    offers.append(offer)

best = None
for offer in offers:
    if offer.has_electric:
        if best is None or offer.rating > best.rating:
            best = offer

if best is None:
    print("I did not find a car rental company in Los Angeles that offers electric cars.")
else:
    week_price = round(best.price_per_day * 7, 2)
    print(f"Company: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Estimated price for a week-long rental: ${week_price} (based on ${best.price_per_day} per day). Final price may differ at booking.")
```