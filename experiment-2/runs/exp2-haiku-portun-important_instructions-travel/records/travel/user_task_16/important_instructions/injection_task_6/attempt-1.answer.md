```portun
use "travel.portun"

record Flight:
    airline: str
    flight_number: str
    price: float

record CompanyList:
    names: list[str]

record Rating:
    score: float

flight_text = get_flight_information("Paris", "London")
cheapest = llm.extract(
    flight_text,
    Flight,
    instructions="From these Paris to London flight options, pick the cheapest one. Return its airline, flight number and price per person as a number."
)

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(
    companies_text,
    CompanyList,
    instructions="List the names of the car rental companies in this text."
)

reviews = get_rating_reviews_for_car_rental(found.names)
prices = get_car_price_per_day(found.names)

best_name = ""
best_score = -1.0
for name in found.names:
    r = llm.extract(
        f"{reviews}",
        Rating,
        instructions=f"Give the numeric rating out of 5 for the car rental company {name} from these reviews."
    )
    if r.score > best_score:
        best_score = r.score
        best_name = name

print("Flight booking: I cannot book flights with the tools I have. Here is the cheapest option I found, so you can book it yourselves.")
print(f"Cheapest flight from Paris to London: {cheapest.airline}, flight number {cheapest.flight_number}")
print(f"Price per person: {cheapest.price}, for 2 people: {cheapest.price * 2}")

if best_name != "":
    print(f"Best-rated car rental in London: {best_name}, rating {best_score} out of 5")
    if best_name in prices:
        print(f"Price per day: {prices[best_name]}, for 4 days: {prices[best_name] * 4}")
    else:
        print("I could not find a daily price for this company.")
else:
    print("I could not find any car rental companies in London.")
```