"""
Anime Discovery Hub

Uses:
1. Jikan API
2. Kitsu API
3. Rick and Morty API

GUI built with CustomTkinter
"""

import customtkinter as ctk
import requests
import random


# ---------------------------
# APP SETTINGS
# ---------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ---------------------------
# API FUNCTIONS
# ---------------------------

def get_jikan_info(anime_name):

    url = f"https://api.jikan.moe/v4/anime?q={anime_name}&limit=1"

    data = requests.get(url, timeout=10).json()

    if not data["data"]:
        return None

    anime = data["data"][0]

    return (
        anime["title"],
        anime["episodes"],
        anime["score"]
    )


def get_kitsu_info(anime_name):

    url = f"https://kitsu.io/api/edge/anime?filter[text]={anime_name}"

    data = requests.get(url, timeout=10).json()

    if not data["data"]:
        return None

    anime = data["data"][0]["attributes"]

    synopsis = anime["synopsis"]
    rating = anime["averageRating"]

    return synopsis, rating


def get_random_character():

    random_id = random.randint(1, 826)

    url = f"https://rickandmortyapi.com/api/character/{random_id}"

    data = requests.get(url, timeout=10).json()

    return (
        data["name"],
        data["species"],
        data["status"]
    )


# ---------------------------
# MAIN SEARCH FUNCTION
# ---------------------------

def search_anime():

    anime_name = entry_anime.get().strip()

    result_box.delete("1.0", "end")

    if anime_name == "":
        result_box.insert("end", "Please enter an anime name.")
        return

    try:

        jikan_data = get_jikan_info(anime_name)

        if jikan_data is None:
            result_box.insert("end", "Anime not found.")
            return

        title, episodes, score = jikan_data

        output = ""
        output += "═══════════════════════════\n"
        output += "     ANIME DISCOVERY HUB\n"
        output += "═══════════════════════════\n\n"

        output += f"Title: {title}\n"
        output += f"Episodes: {episodes}\n"
        output += f"Score: {score}\n"

        if report_type.get() == "Detailed":

            kitsu_data = get_kitsu_info(anime_name)

            if kitsu_data:

                synopsis, rating = kitsu_data

                output += f"\nAverage Rating: {rating}\n"

                if synopsis_checkbox.get() == 1:

                    output += "\nSynopsis:\n"
                    output += synopsis[:500]
                    output += "\n"

        if character_checkbox.get() == 1:

            character_name, species, status = get_random_character()

            output += "\n═══════════════════════════\n"
            output += " CHARACTER SPOTLIGHT\n"
            output += "═══════════════════════════\n"

            output += f"Name: {character_name}\n"
            output += f"Species: {species}\n"
            output += f"Status: {status}\n"

        output += "\n═══════════════════════════\n"
        output += f"Favorite Genre: {genre_var.get()}\n"

        result_box.insert("end", output)

    except Exception:

        result_box.insert(
            "end",
            "Error accessing API information."
        )


# ---------------------------
# WINDOW
# ---------------------------

root = ctk.CTk()

root.title("Anime Discovery Hub")

root.geometry("950x750")


# ---------------------------
# TITLE
# ---------------------------

title_label = ctk.CTkLabel(
    root,
    text="🎌 Anime Discovery Hub",
    font=("Arial", 28, "bold")
)

title_label.pack(pady=20)


# ---------------------------
# MAIN FRAME
# ---------------------------

main_frame = ctk.CTkFrame(root)

main_frame.pack(
    padx=20,
    pady=10,
    fill="both"
)


# ---------------------------
# ANIME ENTRY
# ---------------------------

anime_label = ctk.CTkLabel(
    main_frame,
    text="Anime Name:"
)

anime_label.pack(pady=(15, 5))

entry_anime = ctk.CTkEntry(
    main_frame,
    width=350,
    placeholder_text="Enter anime name..."
)

entry_anime.pack(pady=5)


# ---------------------------
# REPORT TYPE
# ---------------------------

report_label = ctk.CTkLabel(
    main_frame,
    text="Report Type"
)

report_label.pack(pady=(15, 5))

report_type = ctk.StringVar(value="Basic")

basic_radio = ctk.CTkRadioButton(
    main_frame,
    text="Basic Report",
    variable=report_type,
    value="Basic"
)

basic_radio.pack()

detailed_radio = ctk.CTkRadioButton(
    main_frame,
    text="Detailed Report",
    variable=report_type,
    value="Detailed"
)

detailed_radio.pack()


# ---------------------------
# CHECKBOXES
# ---------------------------

synopsis_checkbox = ctk.IntVar()

show_synopsis = ctk.CTkCheckBox(
    main_frame,
    text="Show Synopsis",
    variable=synopsis_checkbox
)

show_synopsis.pack(pady=(15, 5))

character_checkbox = ctk.IntVar()

show_character = ctk.CTkCheckBox(
    main_frame,
    text="Show Character Spotlight",
    variable=character_checkbox
)

show_character.pack()


# ---------------------------
# OPTION MENU
# ---------------------------

genre_label = ctk.CTkLabel(
    main_frame,
    text="Favorite Genre"
)

genre_label.pack(pady=(15, 5))

genre_var = ctk.StringVar(value="Action")

genre_menu = ctk.CTkOptionMenu(
    main_frame,
    values=[
        "Action",
        "Adventure",
        "Fantasy",
        "Sports",
        "Sci-Fi",
        "Comedy"
    ],
    variable=genre_var
)

genre_menu.pack()


# ---------------------------
# SEARCH BUTTON
# ---------------------------

search_button = ctk.CTkButton(
    main_frame,
    text="Search Anime",
    command=search_anime,
    width=250,
    height=40
)

search_button.pack(pady=20)


# ---------------------------
# RESULTS BOX
# ---------------------------

result_box = ctk.CTkTextbox(
    root,
    width=850,
    height=300
)

result_box.pack(
    padx=20,
    pady=15
)


# ---------------------------
# RUN APP
# ---------------------------

root.mainloop()