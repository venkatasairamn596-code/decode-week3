# Simple Recommendation System

recommendations = {
    "action": [
        "Avengers: Endgame",
        "John Wick",
        "Mad Max: Fury Road"
    ],
    "comedy": [
        "3 Idiots",
        "The Mask",
        "Jumanji"
    ],
    "horror": [
        "The Conjuring",
        "Annabelle",
        "Insidious"
    ],
    "romance": [
        "Titanic",
        "The Notebook",
        "La La Land"
    ],
    "science fiction": [
        "Interstellar",
        "Inception",
        "The Matrix"
    ],
    "animation": [
        "Toy Story",
        "Frozen",
        "Finding Nemo"
    ]
}

print("========== Recommendation System ==========")
print("Available Categories:")
print("Action")
print("Comedy")
print("Horror")
print("Romance")
print("Science Fiction")
print("Animation")

choice = input("\nEnter your favorite category: ").lower()

if choice in recommendations:
    print("\nRecommended Movies for You:\n")
    for movie in recommendations[choice]:
        print("-", movie)
else:
    print("\nSorry! No recommendations available for this category.")