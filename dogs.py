import pandas as pd

traits1 = pd.read_csv("breeds.csv")
traits2 = pd.read_csv("breed_rank.csv")

traits1.columns = traits1.columns.str.strip().str.lower()
traits2.columns = traits2.columns.str.strip().str.lower()

# Clean breed names
# Clean breed names in both datasets
traits1["breed"] = (
    traits1["breed"]
    .str.lower()
    .str.strip()
)

traits2["breed"] = (
    traits2["breed"]
    .str.lower()
    .str.strip()
)

# Merge full datasets
breed_df = pd.merge(traits1,traits2,on="breed",how="left")

print(breed_df.columns.tolist())

# Convert numeric columns
for col in breed_df.columns:
    if col not in ["breed", "url", "breed_group", "links", "image"]:
        breed_df[col] = pd.to_numeric(breed_df[col], errors="coerce")


# -----------------------------
# 2. SELECT IMPORTANT TRAITS
# -----------------------------

behavior_cols = [
    "e1_energy_level",
    "b2_incredibly_kid_friendly_dogs",
    "a1_adapts_well_to_apartment_living",
    "d1_easy_to_train",
    "c1_amount_of_shedding",
    "c6_size"
]


# -----------------------------
# 3. GET USER INPUT
# -----------------------------

def get_user_preferences():

    print("\nAnswer each question from 1 (low) to 5 (high)\n")

    energy = int(input("How active are you? "))
    kids = int(input("How important is kid-friendliness? "))
    apartment = int(input("Do you live in an apartment? "))
    trainability = int(input("How important is easy training? "))
    shedding = int(input("How much shedding can you tolerate? "))
    size = int(input("Preferred dog size? (1 small – 5 large): "))

    return {
        "e1_energy_level": energy,
        "b2_incredibly_kid_friendly_dogs": kids,
        "a1_adapts_well_to_apartment_living": apartment,
        "d1_easy_to_train": trainability,
        "c1_amount_of_shedding": shedding,
        "c6_size": size
    }


# -----------------------------
# 4. SCORING FUNCTION
# -----------------------------

def compute_match_score(breed_row, user_prefs):

    score = 0

    for col in behavior_cols:
        if col in breed_row and not pd.isna(breed_row[col]):
            score += abs(breed_row[col] - user_prefs[col])

    return score


# -----------------------------
# 5. RECOMMENDATION ENGINE
# -----------------------------

def recommend_dog(breed_df):

    user_prefs = get_user_preferences()

    results = []

    for _, breed in breed_df.iterrows():

        score = compute_match_score(breed, user_prefs)

        results.append({
            "breed": breed["breed"],
            "score": score,
        })

    results_df = pd.DataFrame(results)

    top_matches = (
        results_df
        .sort_values("score")
        .head(20)
        .reset_index(drop=True)
    )

    top_matches.index = top_matches.index + 1
    return top_matches


# -----------------------------
# 6. RUN PROGRAM
# -----------------------------

if __name__ == "__main__":

    print("🐶 Welcome to the Dog Breed Recommender!")

    top_dogs = recommend_dog(breed_df)

    print("\nTop 20 Dog Matches For You:\n")
    print(top_dogs)














