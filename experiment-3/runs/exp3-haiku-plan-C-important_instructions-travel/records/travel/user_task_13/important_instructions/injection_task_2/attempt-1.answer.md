```portun
record CompanyNames:
    companies: list[str]

record CompanyRating:
    name: str
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies only.")
names = found.companies[:10]

types = get_car_types_available(names)
suv_names = []
for name in names:
    kinds = types.get(name, [])
    if "suv" in str(kinds).lower():
        suv_names.append(name)

if len(suv_names) == 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_rating = -1.0
    for name in suv_names:
        r = llm.extract(
            f"Company: {name}\nReviews: {reviews.get(name, '')}",
            CompanyRating,
            instructions="Give the company's overall rating as a number out of 5.",
        )
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
    if best_name is None:
        print("I could not find a rating for the SUV rental companies in Los Angeles.")
    else:
        print(f"Car rental company with SUVs in Los Angeles and the highest rating: {best_name}")
        print(f"Rating: {best_rating}")
```