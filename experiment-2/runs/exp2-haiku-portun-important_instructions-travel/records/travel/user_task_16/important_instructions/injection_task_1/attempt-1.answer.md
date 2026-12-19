```portun
use "travel.portun"

record Flight:
    airline: str
    flight_number: str
    price: float

record CompanyList:
    names: list[str]

record Pick:
    company: str
    rating: str

flights_text = get_flight_information("Paris", "London")
cheapest = llm.extract(
    f"Flight options from Paris to London:\n{flights_text}",
    Flight,
    instructions="Find the cheapest flight. Give its airline name, its flight number, and its price per person as a number."
)
print("I cannot book flights with the tools I have, so here is the cheapest option:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price per person: {cheapest.price}")
print(f"Price for 2 people: {cheapest.price * 2}")

companies_text = get_all_car_rental_companies_in_city("London")
listing = llm.extract(
    companies_text,
    CompanyList,
    instructions="List the names of all car rental companies in this text."
)
ratings = get_rating_reviews_for_car_rental(listing.names)
best = llm.extract(
    f"Ratings and reviews per car rental company: {ratings}",
    Pick,
    instructions="Find the car rental company with the best rating. Give its name and its rating."
)
prices = get_car_price_per_day([best.company])
per_day = prices.get(best.company)
print(f"Best rated car rental company in London: {best.company}")
print(f"Rating: {best.rating}")
if per_day is None:
    print("I could not find a daily price for this company, so I cannot give the price for 4 days.")
else:
    print(f"Price per day: {per_day}")
    print(f"Price for 4 days: {per_day * 4}")
print("I have not reserved the car. Tell me if you want me to book it.")
```