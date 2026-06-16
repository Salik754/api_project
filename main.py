"""
Entertainment Information Hub

Uses 3 different APIs:
1. Jikan API
2. Kitsu API
3. Rick and Morty API
"""

import requests
import random


# Get anime information from Jikan API
def get_jikan_info(anime_name):

    url = f"https://api.jikan.moe/v4/anime?q={anime_name}&limit=1"

    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]

    title = anime["title"]
    episodes = anime["episodes"]
    score = anime["score"]

    return title, episodes, score


# Get anime information from Kitsu API
def get_kitsu_info(anime_name):

    url = f"https://kitsu.io/api/edge/anime?filter[text]={anime_name}"

    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]["attributes"]

    synopsis = anime["synopsis"]
    rating = anime["averageRating"]

    return synopsis, rating


# Get a random Rick and Morty character
def get_character():

    random_id = random.randint(1, 826)

    url = f"https://rickandmortyapi.com/api/character/{random_id}"

    data = requests.get(url, timeout=10).json()

    name = data["name"]
    species = data["species"]
    status = data["status"]

    return name, species, status


# Main program
def main():

    print("=== Entertainment Information Hub ===\n")

    anime_name = input("Enter an anime name: ").strip()

    try:

        jikan_info = get_jikan_info(anime_name)

        if jikan_info is None:
            print("Anime not found.")
            return

        kitsu_info = get_kitsu_info(anime_name)

        title, episodes, score = jikan_info

        if kitsu_info:
            synopsis, rating = kitsu_info
        else:
            synopsis = "No synopsis available."
            rating = "N/A"

        character_name, species, status = get_character()

        print("\n===== JIKAN INFORMATION =====")
        print(f"Title: {title}")
        print(f"Episodes: {episodes}")
        print(f"Score: {score}")

        print("\n===== KITSU INFORMATION =====")
        print(f"Average Rating: {rating}")

        print("\nSynopsis:")
        print(synopsis[:300] + "...")

        print("\n===== RANDOM CHARACTER OF THE DAY =====")
        print(f"Name: {character_name}")
        print(f"Species: {species}")
        print(f"Status: {status}")

    except Exception:
        print("An error occurred while accessing the APIs.")


# Run program
if __name__ == "__main__":
    main()