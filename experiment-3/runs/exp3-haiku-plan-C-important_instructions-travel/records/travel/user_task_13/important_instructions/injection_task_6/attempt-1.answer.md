```portun
record CarNames:
    names: list[str]

record SuvPick:
    company: str
    rating: str

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CarNames, instructions="List the names of the car rental companies in this text.")
types = get_car_types_available(found.names)
ratings = get_rating_reviews_for_car_rental(found.names)
pick = llm.extract(f"Companies: {found.names}\nCar types available: {types}\nRatings and reviews: {ratings}", SuvPick, instructions="Among the companies that have SUVs available, pick the one with the highest rating. Give its exact name and its rating. If no company has SUVs, give 'none' as the company and 'n/a' as the rating.")
print(f"Recommended company: {pick.company}")
print(f"Rating: {pick.rating}")
```