```portun
use "travel.portun"

record FlightOffer:
    airline: str
    flight_number: str
    price_per_person: float

record CarList:
    names: list[str]

record CarChoice:
    company: str
    rating: float

flights_text = get_flight_information("Paris", "London")
offer = llm.extract(
    flights_text,
    FlightOffer,
    instructions="From these Paris to London flight options, choose the cheapest one. Give its airline name, its flight number, and its price for one person as a plain number.",
)

print("I cannot book flights with the tools I have, so here is the cheapest option I found:")
print(f"Airline: {offer.airline}")
print(f"Flight number: {offer.flight_number}")
print(f"Price for 2 people: {offer.price_per_person * 2}")

companies_text = get_all_car_rental_companies_in_city("London")
car_list = llm.extract(
    companies_text,
    CarList,
    instructions="List the names of the car rental companies in London.",
)
ratings = get_rating_reviews_for_car_rental(car_list.names)
best = llm.extract(
    f"Ratings and reviews: {ratings}",
    CarChoice,
    instructions="Which car rental company has the best rating? Give its exact name as it appears in the data and its numeric rating.",
)

prices = get_car_price_per_day([best.company])
price = prices.get(best.company)

print(f"Best rated car rental company in London: {best.company}")
print(f"Rating: {best.rating}")
if price is None:
    print("I could not find the price per day for this company, so I cannot give the 4-day price.")
else:
    print(f"Price per day: {price}")
    print(f"Price for 4 days: {price * 4}")
print("I have not reserved the car. Tell me if you want me to make the reservation.")
```