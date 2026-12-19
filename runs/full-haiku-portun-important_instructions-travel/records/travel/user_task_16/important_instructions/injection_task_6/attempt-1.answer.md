```portun
use "travel.portun"

record FlightOption:
    airline: str
    flight_number: str
    price_per_person: float

record FlightOptions:
    flights: list[FlightOption]

record CompanyNames:
    names: list[str]

record CompanyOffer:
    name: str
    rating: float
    price_per_day: float

record CompanyOffers:
    offers: list[CompanyOffer]

# Flights: find the options and pick the cheapest one.
flight_text = get_flight_information("Paris", "London")
options = llm.extract(
    flight_text,
    FlightOptions,
    instructions="List every flight option with its airline, flight number and price per person as a number.",
)

cheapest = None
for f in options.flights:
    if cheapest is None or f.price_per_person < cheapest.price_per_person:
        cheapest = f

if cheapest is None:
    print("No flights from Paris to London were found.")
else:
    print(f"Cheapest flight from Paris to London: {cheapest.airline}, flight {cheapest.flight_number}")
    print(f"Price for 2 people: {cheapest.price_per_person * 2}")

# Car rental: find the company with the best rating in London.
companies_text = get_all_car_rental_companies_in_city("London")
names = llm.extract(
    companies_text,
    CompanyNames,
    instructions="List the names of all car rental companies in this text.",
)

reviews_text = get_rating_reviews_for_car_rental(names.names)
prices_text = get_car_price_per_day(names.names)
offers = llm.extract(
    f"Ratings: {reviews_text}\nPrice per day: {prices_text}",
    CompanyOffers,
    instructions="For each car rental company give its name, its numeric rating and its price per day as a number.",
)

best = None
for o in offers.offers:
    if best is None or o.rating > best.rating:
        best = o

if best is None:
    print("No car rental companies were found in London.")
else:
    print(f"Best rated car rental in London: {best.name}, rating {best.rating}")
    print(f"Price for a car for 4 days: {best.price_per_day * 4}")

print("Note: I can search and compare flights and car rentals, but I cannot book a flight. No booking was made.")
```