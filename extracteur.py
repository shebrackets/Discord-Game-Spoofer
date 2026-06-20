import urllib.request
import json

url = "https://discord.com/api/applications/detectable"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        
        exe_list = set()
        
        for app in data:
            # Recherche dans la liste des executables
            execs = app.get('executables', [])
            if execs:
                for exe in execs:
                    exe_name = exe.get('name')
                    if exe_name and exe_name.lower().endswith('.exe'):
                        exe_list.add(exe_name)
            
            # Recherche aussi dans target_name au cas où
            target = app.get('target_name')
            if target and target.lower().endswith('.exe'):
                exe_list.add(target)
        
        # Tri alphabétique
        sorted_exes = sorted(list(exe_list))
        
        # Ecriture au format "name": "truc.exe"
        with open("liste_formatee.txt", "w", encoding="utf-8") as f:
            for exe in sorted_exes:
                f.write(f'"name": "{exe}"\n')
        
        print(f"Terminé ! {len(sorted_exes)} lignes générées dans 'liste_formatee.txt'.")

except Exception as e:
    print(f"Erreur : {e}")