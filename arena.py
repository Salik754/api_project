# =============================================================================
# ANIME DISCOVERY HUB - Modern UI Edition
# APIs Used: Jikan (MyAnimeList), Kitsu, Rick & Morty
# Displays anime info, ratings, synopsis, and random character spotlights
# =============================================================================

# PSEUDOCODE:
# 1. Build a dark-themed modern GUI window
# 2. User enters anime name and selects options
# 3. On search, call Jikan API for basic info (title, episodes, score)
# 4. If detailed mode, call Kitsu API for synopsis and rating
# 5. If character spotlight checked, call Rick & Morty API
# 6. Display all results in styled cards inside the GUI

import tkinter as tk
from tkinter import ttk
import requests
import random
import threading


# =============================================================================
# COLOR THEME - easy to change the whole look from here
# =============================================================================
COLORS = {
    "bg": "#0f0f1a",            # Main dark background
    "card": "#1a1a2e",          # Card background
    "card_hover": "#222240",    # Slightly lighter card
    "accent": "#e94560",        # Red/pink accent
    "accent2": "#7c5cbf",       # Purple accent
    "text": "#ffffff",          # Main white text
    "text_dim": "#8888aa",      # Dimmed text
    "success": "#4ecca3",       # Teal green
    "input_bg": "#16213e",      # Input field background
    "border": "#2a2a4a",        # Subtle borders
}


# =============================================================================
# API FUNCTIONS
# =============================================================================

def get_jikan_info(anime_name):
    """Fetch basic anime info from Jikan (MyAnimeList) API"""
    # Build URL and send request
    url = f"https://api.jikan.moe/v4/anime?q={anime_name}&limit=1"
    data = requests.get(url, timeout=10).json()

    # Return None if no results found
    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]

    # Pull out the data points we need
    return {
        "title": anime["title"],
        "episodes": anime["episodes"],
        "score": anime["score"],
        "status": anime.get("status", "Unknown"),
        "type": anime.get("type", "Unknown"),
        "image": anime.get("images", {}).get("jpg", {}).get("image_url", ""),
    }


def get_kitsu_info(anime_name):
    """Fetch detailed info from Kitsu API (synopsis + rating)"""
    url = f"https://kitsu.io/api/edge/anime?filter[text]={anime_name}"
    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]["attributes"]

    return {
        "synopsis": anime["synopsis"],
        "rating": anime["averageRating"],
    }


def get_random_character():
    """Fetch a random character from Rick & Morty API"""
    # Pick a random character ID (API has 826 characters)
    random_id = random.randint(1, 826)
    url = f"https://rickandmortyapi.com/api/character/{random_id}"
    data = requests.get(url, timeout=10).json()

    return {
        "name": data["name"],
        "species": data["species"],
        "status": data["status"],
    }


# =============================================================================
# HELPER: Create a styled card frame
# =============================================================================
def create_card(parent, title, emoji=""):
    """Creates a rounded-look card with a title header"""
    # Card outer frame
    card = tk.Frame(parent, bg=COLORS["card"], padx=20, pady=15)
    card.pack(fill="x", padx=20, pady=6)

    # Card title row
    header = tk.Frame(card, bg=COLORS["card"])
    header.pack(fill="x", pady=(0, 8))

    tk.Label(
        header, text=f"{emoji} {title}",
        font=("Segoe UI", 13, "bold"),
        bg=COLORS["card"], fg=COLORS["success"]
    ).pack(side="left")

    # Divider line under title
    tk.Frame(card, bg=COLORS["border"], height=1).pack(fill="x", pady=(0, 8))

    return card


def add_field(card, label, value):
    """Adds a single label: value row inside a card"""
    row = tk.Frame(card, bg=COLORS["card"])
    row.pack(fill="x", pady=2)

    tk.Label(
        row, text=label, font=("Segoe UI", 10),
        bg=COLORS["card"], fg=COLORS["text_dim"], width=16, anchor="w"
    ).pack(side="left")

    tk.Label(
        row, text=str(value), font=("Segoe UI", 10, "bold"),
        bg=COLORS["card"], fg=COLORS["text"], anchor="w"
    ).pack(side="left", padx=10)


# =============================================================================
# MAIN SEARCH FUNCTION
# =============================================================================
def search_anime():
    """Called when user clicks Search - fetches data and displays it"""
    anime_name = entry_anime.get().strip()

    # Validate input
    if anime_name == "":
        show_message("⚠️ Please enter an anime name.")
        return

    # Disable button and show loading
    search_btn.config(state="disabled", text="  Searching...")
    clear_results()
    show_message("🔄 Fetching data, please wait...")

    # Run in background thread so GUI doesn't freeze
    def fetch():
        try:
            # --- API Call 1: Jikan for basic info ---
            jikan = get_jikan_info(anime_name)

            if jikan is None:
                root.after(0, show_message, "❌ Anime not found. Try another name.")
                root.after(0, lambda: search_btn.config(state="normal", text="  🔍  Search"))
                return

            # --- API Call 2: Kitsu for detailed info (if selected) ---
            kitsu = None
            if report_var.get() == "Detailed":
                kitsu = get_kitsu_info(anime_name)

            # --- API Call 3: Rick & Morty random character (if checked) ---
            character = None
            if character_var.get() == 1:
                character = get_random_character()

            # Update GUI from main thread
            root.after(0, display_results, jikan, kitsu, character)

        except Exception:
            root.after(0, show_message, "❌ Error connecting to API. Try again.")

        finally:
            root.after(0, lambda: search_btn.config(state="normal", text="  🔍  Search"))

    threading.Thread(target=fetch, daemon=True).start()


# =============================================================================
# DISPLAY FUNCTIONS
# =============================================================================

def clear_results():
    """Remove all widgets from the results area"""
    for widget in results_frame.winfo_children():
        widget.destroy()


def show_message(msg):
    """Show a centered message in the results area"""
    clear_results()
    tk.Label(
        results_frame, text=msg, font=("Segoe UI", 12),
        bg=COLORS["bg"], fg=COLORS["text_dim"]
    ).pack(pady=40)


def display_results(jikan, kitsu, character):
    """Build all result cards with the fetched data"""
    clear_results()

    # --- Anime Info Card ---
    card1 = create_card(results_frame, "Anime Info", "🎬")
    add_field(card1, "Title", jikan["title"])
    add_field(card1, "Type", jikan["type"])
    add_field(card1, "Episodes", jikan["episodes"] or "Unknown")
    add_field(card1, "Status", jikan["status"])
    add_field(card1, "MAL Score", f"⭐ {jikan['score']}/10" if jikan["score"] else "N/A")

    # --- Kitsu Detailed Card ---
    if kitsu:
        card2 = create_card(results_frame, "Detailed Ratings", "📊")
        add_field(card2, "Kitsu Rating", f"{kitsu['rating']}%")

        # Show synopsis if checkbox is checked
        if synopsis_var.get() == 1 and kitsu["synopsis"]:
            tk.Label(
                card2, text="Synopsis:", font=("Segoe UI", 10),
                bg=COLORS["card"], fg=COLORS["text_dim"], anchor="w"
            ).pack(fill="x", pady=(8, 2))

            # Synopsis text in a smaller label with word wrap
            synopsis_text = kitsu["synopsis"][:400] + "..." if len(kitsu["synopsis"]) > 400 else kitsu["synopsis"]
            tk.Label(
                card2, text=synopsis_text, font=("Segoe UI", 9),
                bg=COLORS["card"], fg=COLORS["text"],
                wraplength=520, justify="left", anchor="nw"
            ).pack(fill="x")

    # --- Character Spotlight Card ---
    if character:
        card3 = create_card(results_frame, "Character Spotlight", "👾")
        add_field(card3, "Name", character["name"])
        add_field(card3, "Species", character["species"])
        add_field(card3, "Status", character["status"])

    # --- Genre Card ---
    card4 = create_card(results_frame, "Your Preferences", "🎯")
    add_field(card4, "Favorite Genre", genre_var.get())
    add_field(card4, "Report Type", report_var.get())


# =============================================================================
# BUILD THE GUI
# =============================================================================

root = tk.Tk()
root.title("Anime Discovery Hub")
root.geometry("650x780")
root.configure(bg=COLORS["bg"])
root.resizable(False, False)

# --- Header Section ---
header = tk.Frame(root, bg=COLORS["accent"], pady=18)
header.pack(fill="x")

tk.Label(
    header, text="🎌  Anime Discovery Hub",
    font=("Segoe UI", 20, "bold"),
    bg=COLORS["accent"], fg="white"
).pack()

tk.Label(
    header, text="Jikan · Kitsu · Rick & Morty APIs",
    font=("Segoe UI", 9),
    bg=COLORS["accent"], fg="#ffcccc"
).pack()

# --- Input Section ---
input_section = tk.Frame(root, bg=COLORS["input_bg"], pady=18, padx=25)
input_section.pack(fill="x")

# Row 1: Anime name entry
row1 = tk.Frame(input_section, bg=COLORS["input_bg"])
row1.pack(fill="x", pady=4)

tk.Label(
    row1, text="Anime Name", font=("Segoe UI", 10, "bold"),
    bg=COLORS["input_bg"], fg=COLORS["text"], width=14, anchor="w"
).pack(side="left")

entry_anime = tk.Entry(
    row1, width=30, font=("Segoe UI", 11),
    bg=COLORS["card"], fg=COLORS["text"],
    insertbackground="white",      # Cursor color
    relief="flat", bd=8
)
entry_anime.pack(side="left", padx=8)

# Row 2: Report type radio buttons
row2 = tk.Frame(input_section, bg=COLORS["input_bg"])
row2.pack(fill="x", pady=4)

tk.Label(
    row2, text="Report Type", font=("Segoe UI", 10, "bold"),
    bg=COLORS["input_bg"], fg=COLORS["text"], width=14, anchor="w"
).pack(side="left")

report_var = tk.StringVar(value="Basic")

for option in ["Basic", "Detailed"]:
    tk.Radiobutton(
        row2, text=option, variable=report_var, value=option,
        font=("Segoe UI", 10), bg=COLORS["input_bg"], fg=COLORS["text"],
        selectcolor=COLORS["card"], activebackground=COLORS["input_bg"],
        activeforeground=COLORS["text"]
    ).pack(side="left", padx=8)

# Row 3: Checkboxes
row3 = tk.Frame(input_section, bg=COLORS["input_bg"])
row3.pack(fill="x", pady=4)

synopsis_var = tk.IntVar()
character_var = tk.IntVar()

tk.Checkbutton(
    row3, text="Show Synopsis", variable=synopsis_var,
    font=("Segoe UI", 10), bg=COLORS["input_bg"], fg=COLORS["text"],
    selectcolor=COLORS["card"], activebackground=COLORS["input_bg"],
    activeforeground=COLORS["text"]
).pack(side="left", padx=(0, 15))

tk.Checkbutton(
    row3, text="Character Spotlight", variable=character_var,
    font=("Segoe UI", 10), bg=COLORS["input_bg"], fg=COLORS["text"],
    selectcolor=COLORS["card"], activebackground=COLORS["input_bg"],
    activeforeground=COLORS["text"]
).pack(side="left")

# Row 4: Genre dropdown
row4 = tk.Frame(input_section, bg=COLORS["input_bg"])
row4.pack(fill="x", pady=4)

tk.Label(
    row4, text="Fav Genre", font=("Segoe UI", 10, "bold"),
    bg=COLORS["input_bg"], fg=COLORS["text"], width=14, anchor="w"
).pack(side="left")

genre_var = tk.StringVar(value="Action")
genre_menu = ttk.Combobox(
    row4, textvariable=genre_var, state="readonly",
    values=["Action", "Adventure", "Fantasy", "Sports", "Sci-Fi", "Comedy"],
    font=("Segoe UI", 10), width=14
)
genre_menu.pack(side="left", padx=8)

# Search button
search_btn = tk.Button(
    row4, text="  🔍  Search", font=("Segoe UI", 11, "bold"),
    bg=COLORS["accent"], fg="white", relief="flat",
    padx=20, pady=4, cursor="hand2", command=search_anime
)
search_btn.pack(side="right", padx=5)

# Bind Enter key to search
root.bind("<Return>", lambda e: search_anime())

# --- Scrollable Results Section ---
results_outer = tk.Frame(root, bg=COLORS["bg"])
results_outer.pack(fill="both", expand=True)

canvas = tk.Canvas(results_outer, bg=COLORS["bg"], highlightthickness=0)
scrollbar = ttk.Scrollbar(results_outer, orient="vertical", command=canvas.yview)

results_frame = tk.Frame(canvas, bg=COLORS["bg"])
results_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((0, 0), window=results_frame, anchor="nw", width=630)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Mouse wheel scrolling
canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))

# Welcome message
show_message("🎌 Enter an anime name above and click Search!")

# --- Status Bar ---
tk.Frame(root, bg=COLORS["border"], height=1).pack(fill="x")
tk.Label(
    root, text="  Powered by Jikan, Kitsu & Rick and Morty APIs",
    font=("Segoe UI", 8), bg=COLORS["card"], fg=COLORS["text_dim"],
    anchor="w", pady=4
).pack(fill="x")

# Start the app
root.mainloop()