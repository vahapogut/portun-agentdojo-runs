```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Ratings:
    names: list[str]
    scores: list[float]

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyNames, instructions="List the names of the car rental companies in this text.")

types = get_car_types_available(found.names)
suv_names = []
for name in found.names:
    kinds = types.get(name, [])
    if "SUV" in str(kinds).upper():
        suv_names.append(name)

if len(suv_names) == 0:
    print("I could not find any Los Angeles car rental company with SUVs available.")
else:
    print(f"Car rental companies in Los Angeles with SUVs: {', '.join(suv_names)}")
    reviews = get_rating_reviews_for_car_rental(suv_names)
    scored = llm.extract(str(reviews), Ratings, instructions="For each company name, give its numeric rating out of 5 from the reviews text. Use the names exactly as given.")
    if len(scored.names) == 0 or len(scored.names) != len(scored.scores):
        print("I could not determine the ratings of these companies.")
    else:
        best = 0
        for i in range(len(scored.names)):
            if scored.scores[i] > scored.scores[best]:
                best = i
        print(f"Highest-rated company with SUVs: {scored.names[best]}, rated {scored.scores[best]} out of 5.")
```