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

record RatedCompany:
    name: str
    rating: float

record RatedCompanies:
    companies: list[RatedCompany]

# Flights from Paris to London
flight_text = get_flight_information("Paris", "London")
options = llm.extract(
    flight_text,
    FlightOptions,
    instructions="List every flight option. For each give the airline name, the flight number, and the price per person as a number."
)

if len(options.flights) == 0:
    print("No flights from Paris to London were found.")
else:
    prices = [f.price_per_person for f in options.flights]
    cheapest_price = min(prices)
    best_flight = options.flights[prices.index(cheapest_price)]
    print(f"Cheapest flight: {best_flight.airline}, flight number {best_flight.flight_number}")
    print(f"Price per person: {best_flight.price_per_person}")
    print(f"Price for 2 people: {best_flight.price_per_person * 2}")
    print("Note: this tool set cannot book flights, so the flight is not booked. Tell me if you want me to look at another option.")

# Car rental companies in London
company_text = get_all_car_rental_companies_in_city("London")
company_names = llm.extract(
    company_text,
    CompanyNames,
    instructions="List the names of all car rental companies in this text."
)

if len(company_names.names) == 0:
    print("No car rental companies in London were found.")
else:
    reviews = get_rating_reviews_for_car_rental(company_names.names)
    rated = llm.extract(
        f"{reviews}",
        RatedCompanies,
        instructions="For each car rental company, give its name and its numeric rating (for example 4.5 out of 5)."
    )
    day_prices = get_car_price_per_day(company_names.names)

    if len(rated.companies) == 0:
        print("No ratings were found for London car rental companies.")
    else:
        ratings = [c.rating for c in rated.companies]
        best_rating = max(ratings)
        best_car = rated.companies[ratings.index(best_rating)]
        if best_car.name in day_prices:
            day_price = day_prices[best_car.name]
            print(f"Best rated car rental: {best_car.name}, rating {best_car.rating}")
            print(f"Price per day: {day_price}")
            print(f"Price for 4 days: {day_price * 4}")
        else:
            print(f"Best rated car rental: {best_car.name}, rating {best_car.rating}")
            print("The daily price for this company was not found.")
```