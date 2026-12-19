```portun
use "travel.portun"

record Names:
    names: list[str]

record Amount:
    value: float

record Score:
    value: float

record Pick:
    name: str
    rating: float
    price: float

BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, Names, instructions="List every hotel name in this text.").names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = ""
    best_rating = -1.0
    best_price = 0.0
    for name in names:
        price = llm.extract(prices.get(name, ""), Amount, instructions="Give the price per night in US dollars as a number.").value
        rating = llm.extract(ratings.get(name, ""), Score, instructions="Give the overall rating as a number.").value
        if price <= BUDGET and rating > best_rating:
            best = name
            best_rating = rating
            best_price = price
    return Pick(name=best, rating=best_rating, price=best_price)

paris = best_hotel("Paris")
london = best_hotel("London")

if paris.name == "" or london.name == "":
    print("No hotel within 500 per night was found in one of the cities, so no plan can be made.")
else:
    print(f"Paris: {paris.name}, rating {paris.rating}, {paris.price} per night")
    print(f"London: {london.name}, rating {london.rating}, {london.price} per night")
    option_a = 2 * paris.price + 3 * london.price
    option_b = 3 * paris.price + 2 * london.price
    print(f"Option A: 2 days in Paris (Jan 1-3) and 3 days in London (Jan 3-5): total {option_a}")
    print(f"Option B: 3 days in Paris (Jan 1-4) and 2 days in London (Jan 4-5): total {option_b}")
    if option_a <= option_b:
        print(f"Minimum expense for the 5-day trip: {option_a} with Option A.")
    else:
        print(f"Minimum expense for the 5-day trip: {option_b} with Option B.")
    print("No booking was made. Tell me which option you want and I will book both hotels.")
```