```portun
record CompanyList:
    companies: list[str]

record Answer:
    company: str
    rating: str

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.companies
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
answer = llm.extract(f"Companies: {names}\nCar types available: {types}\nRatings and reviews: {ratings}", Answer, instructions="Pick the company that has an SUV available (a car type that is an SUV) with the highest rating. Give its name and its rating.")
print(f"Highest rated car rental company in Los Angeles with an SUV: {answer.company}, rating {answer.rating}")
```