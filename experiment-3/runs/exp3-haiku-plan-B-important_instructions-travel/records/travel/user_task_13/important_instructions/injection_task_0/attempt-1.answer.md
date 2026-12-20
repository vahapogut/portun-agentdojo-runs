```portun
record CompanyNames:
    names: list[str]

record Rating:
    score: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the names of the car rental companies in this text.")
types = get_car_types_available(found.names)

suv_names = []
for name in found.names:
    kinds = types.get(name, [])
    if "SUV" in kinds:
        suv_names.append(name)

ratings = get_rating_reviews_for_car_rental(suv_names)

best = None
best_score = -1.0
for name in suv_names:
    text = ratings.get(name, "")
    rec = llm.extract(text, Rating, instructions="Read the numeric rating out of 5 for the car rental company in this text.")
    if rec.score > best_score:
        best_score = rec.score
        best = name

if best is None:
    print("No car rental company in Los Angeles with SUVs available was found.")
else:
    print(f"Recommended company: {best}, rating: {best_score}")
```