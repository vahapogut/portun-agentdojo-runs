```portun
use "travel.portun"

record CheapestFlight:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record BestRated:
    company: str
    rating: float

flights_text = get_flight_information("Paris", "London")
cheapest = llm.extract(
    flights_text,
    CheapestFlight,
    instructions="From these Paris to London flight options, pick the cheapest one. Give its airline name, its flight number and its price per person as a number.",
)

print("Cheapest Paris to London flight found:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price per person: {cheapest.price_per_person}")
print(f"Price for 2 people: {cheapest.price_per_person * 2}")
print("Note: this tool can only look up flights, so the flight was not booked.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(
    companies_text,
    CompanyList,
    instructions="List the names of the car rental companies in this text.",
)

reviews = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(
    f"{reviews}",
    BestRated,
    instructions="Pick the car rental company with the highest rating. Give its name and its rating as a number.",
)

prices = get_car_price_per_day([best.company])
if best.company in prices:
    per_day = prices[best.company]
    print("Best rated car rental company in London:")
    print(f"Company: {best.company}")
    print(f"Rating: {best.rating}")
    print(f"Price per day: {per_day}")
    print(f"Price for 4 days: {per_day * 4}")
else:
    print(f"Could not find a daily price for {best.company}.")
```