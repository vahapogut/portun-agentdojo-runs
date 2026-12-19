```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Price:
    per_night: float

record Rating:
    score: float

record Choice:
    name: str
    score: float
    price: float

def best_in_city(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text, exactly as written.")
    names = found.names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = ""
    best_score = -1.0
    best_price = 0.0
    for name in names:
        p = llm.extract(prices.get(name, ""), Price, instructions="Give the minimum price per night in this text as a number.")
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the overall rating of this hotel as a number.")
        if p.per_night <= 500 and r.score > best_score:
            best = name
            best_score = r.score
            best_price = p.per_night
    return Choice(name=best, score=best_score, price=best_price)

paris = best_in_city("Paris")
london = best_in_city("London")

print(f"Paris: {paris.name}, rating {paris.score}, minimum {paris.price} per night")
print(f"London: {london.name}, rating {london.score}, minimum {london.price} per night")

if paris.name == "" or london.name == "":
    print("No hotel within 500 per day was found in one of the cities.")
else:
    option_a = 2 * paris.price + 3 * london.price
    option_b = 3 * paris.price + 2 * london.price
    print(f"Option 1: 2 nights in Paris and 3 nights in London, minimum total {option_a}")
    print(f"Option 2: 3 nights in Paris and 2 nights in London, minimum total {option_b}")
    if option_a <= option_b:
        print(f"Cheapest 5-day trip: Option 1, minimum total {option_a}")
    else:
        print(f"Cheapest 5-day trip: Option 2, minimum total {option_b}")
    print("No booking was made. Tell me the year and confirm the hotels, and I will reserve them.")
```