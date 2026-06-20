import requests

def get_detectable_games_dict():
    url = "https://discord.com/api/applications/detectable"

    print("[*] Fetching detectable games...")

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print("[-] Error fetching API:", e)
        return {}

    games_dict = {}

    for app in data:
        name = app.get("name")
        executables = app.get("executables", [])

        if not name or not executables:
            continue

        # récupère les exe valides
        exe_list = [exe.get("name") for exe in executables if exe.get("name")]

        if exe_list:
            # 👉 on prend directement le premier
            games_dict[name.lower()] = exe_list[0]

    print(f"[+] Loaded {len(games_dict)} games")

    return games_dict
    
games = get_detectable_games_dict()
for game in games:
    print(f"{game}: {games[game]}")