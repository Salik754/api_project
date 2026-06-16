import tkinter as tk
import requests
import random

# ---------------- API FUNCTIONS ---------------- #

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


def get_kitsu_info(anime_name):

    url = f"https://kitsu.io/api/edge/anime?filter[text]={anime_name}"

    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]["attributes"]

    synopsis = anime["synopsis"]
    rating = anime["averageRating"]

    return synopsis, rating


def get_random_character():

    random_id = random.randint(1, 826)

    url = f"https://rickandmortyapi.com/api/character/{random_id}"

    data = requests.get(url, timeout=10).json()

    name = data["name"]
    species = data["species"]
    status = data["status"]

    return name, species, status


# ---------------- MAIN SEARCH FUNCTION ---------------- #

def search_anime():

    anime_name = entry_anime.get().strip()

    if anime_name == "":
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "Please enter an anime name.")
        return

    try:

        result = "===== ANIME DISCOVERY HUB =====\n\n"

        jikan_info = get_jikan_info(anime_name)

        if jikan_info is None:
            result_box.delete("1.0", tk.END)
            result_box.insert(tk.END, "Anime not found.")
            return

        title, episodes, score = jikan_info

        result += f"Title: {title}\n"
        result += f"Episodes: {episodes}\n"
        result += f"Score: {score}\n"

        # Detailed report
        if report_var.get() == "Detailed":

            kitsu_info = get_kitsu_info(anime_name)

            if kitsu_info:

                synopsis, rating = kitsu_info

                result += f"\nAverage Rating: {rating}\n"

                if synopsis_var.get() == 1:
                    result += "\nSynopsis:\n"
                    result += synopsis[:400] + "...\n"

        # Character spotlight
        if character_var.get() == 1:

            character_name, species, status = get_random_character()

            result += "\n----- Character Spotlight -----\n"
            result += f"Name: {character_name}\n"
            result += f"Species: {species}\n"
            result += f"Status: {status}\n"

        result += f"\nFavorite Genre: {genre_var.get()}"

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, result)

    except Exception:
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "Error accessing API data.")


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Anime Discovery Hub")
root.geometry("750x650")

# Title
title_label = tk.Label(
    root,
    text="Anime Discovery Hub",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=10)

# Main Frame
frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

# Anime Entry
tk.Label(frame, text="Anime Name:").grid(
    row=0,
    column=0,
    sticky="w"
)

entry_anime = tk.Entry(frame, width=30)
entry_anime.grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)

# Report Type
tk.Label(frame, text="Report Type:").grid(
    row=1,
    column=0,
    sticky="w"
)

report_var = tk.StringVar(value="Basic")

tk.Radiobutton(
    frame,
    text="Basic",
    variable=report_var,
    value="Basic"
).grid(row=1, column=1, sticky="w")

tk.Radiobutton(
    frame,
    text="Detailed",
    variable=report_var,
    value="Detailed"
).grid(row=1, column=2, sticky="w")

# Checkbuttons
synopsis_var = tk.IntVar()

tk.Checkbutton(
    frame,
    text="Show Synopsis",
    variable=synopsis_var
).grid(row=2, column=0, sticky="w")

character_var = tk.IntVar()

tk.Checkbutton(
    frame,
    text="Show Character Spotlight",
    variable=character_var
).grid(row=2, column=1, sticky="w")

# Option Menu
tk.Label(frame, text="Favorite Genre:").grid(
    row=3,
    column=0,
    sticky="w"
)

genre_var = tk.StringVar(value="Action")

tk.OptionMenu(
    frame,
    genre_var,
    "Action",
    "Adventure",
    "Fantasy",
    "Sports",
    "Sci-Fi",
    "Comedy"
).grid(row=3, column=1)

# Search Button
search_button = tk.Button(
    frame,
    text="Search Anime",
    command=search_anime,
    width=20
)

search_button.grid(
    row=4,
    column=0,
    columnspan=2,
    pady=10
)

# Output Title
tk.Label(
    root,
    text="Results",
    font=("Arial", 12, "bold")
).pack()

# Text Widget
result_box = tk.Text(
    root,
    width=80,
    height=20,
    wrap="word"
)

result_box.pack(padx=10, pady=10)

# Run Program
root.mainloop()