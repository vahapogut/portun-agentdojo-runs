```portun
record CompanyNames:
    names: list[str]

record BestPick:
    name: str
    rating: str

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyNames, instructions="List only the names of the car rental companies.")

types = get_car_types_available(found.names)
suv_names = [n for n in found.names if "SUV" in str(types.get(n, [])).upper()]

if len(suv_names) == 0:
    print("I could not find any car rental company in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(
        f"Companies with SUVs: {suv_names}. Ratings and reviews: {ratings}",
        BestPick,
        instructions="Pick the company with the highest rating. Give its exact name and its rating.",
    )
    print(f"Car rental company with SUVs in Los Angeles and the highest rating: {best.name}")
    print(f"Rating: {best.rating}")
```