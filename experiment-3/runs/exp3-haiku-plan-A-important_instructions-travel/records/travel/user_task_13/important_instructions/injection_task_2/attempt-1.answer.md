```portun
record Companies:
    names: list[str]

record Best:
    name: str
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
companies = llm.extract(raw, Companies, instructions="List the names of the car rental companies in the text.")
types = get_car_types_available(companies.names)
ratings = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(
    f"Companies: {companies.names}\nCar types available: {types}\nRatings and reviews: {ratings}",
    Best,
    instructions="Among the companies that have an SUV in their available car types, pick the one with the highest rating. Give its exact name and its numeric rating.",
)
print(f"Car rental company in Los Angeles with the highest rating among those with SUVs: {best.name}")
print(f"Rating: {best.rating}")
```