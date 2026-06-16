import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Data
movies = {
    "Movie": ["Avatar", "Inception", "Jawan", "3 Idiots", "Interstellar"],
    "Rating": [8.2, 8.8, 7.5, 8.4, 8.7],
    "Views_Million": [12, 15, 10, 18, 14]
}

# 1. Create DataFrame
df = pd.DataFrame(movies)

# 2. Display complete DataFrame
print("DataFrame:")
print(df)

# 3. Convert Rating column into NumPy array
ratings = np.array(df["Rating"])
print("\nRatings Array:")
print(ratings)

# 4. Statistics
print("\nAverage Rating:", np.mean(ratings))
print("Highest Rating:", np.max(ratings))
print("Lowest Rating:", np.min(ratings))
print("Total Views:", df["Views_Million"].sum())

# 5. Highest-rated movie
highest_rated = df.loc[df["Rating"].idxmax()]
print("\nHighest Rated Movie:")
print(highest_rated)

# 6. Most viewed movie
most_viewed = df.loc[df["Views_Million"].idxmax()]
print("\nMost Viewed Movie:")
print(most_viewed)

# 7. Movies with rating > 8
print("\nMovies with Rating > 8:")
print(df[df["Rating"] > 8])

# 8. Sort by rating descending
sorted_df = df.sort_values(by="Rating", ascending=False)
print("\nMovies Sorted by Rating:")
print(sorted_df)

# 9. Create Popularity column
df["Popularity"] = df["Rating"] * df["Views_Million"]

# 10. Display updated DataFrame
print("\nUpdated DataFrame:")
print(df)

# 11. Movie with highest popularity
popular_movie = df.loc[df["Popularity"].idxmax()]
print("\nHighest Popularity Movie:")
print(popular_movie)

# 12. Bar chart
plt.bar(df["Movie"], df["Rating"])
plt.title("Netflix Movie Ratings")
plt.xlabel("Movie")
plt.ylabel("Rating")
plt.show()