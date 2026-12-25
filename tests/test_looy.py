import pathlib, runpy
root = pathlib.Path(__file__).resolve().parent.parent
t = runpy.run_path(str(root / "config/includes.chroot_after_packages/usr/local/bin/looy"))["translate"]
def cmd(p):
    r = t(p)
    return r and r[0]
apt = [["sudo", "apt", "install", "ssh"]]
for p in ["installer ssh", "je veux installer ssh", "Installe le paquet SSH."]:
    assert cmd(p) == apt and t(p)[1], p
assert cmd("affiche les fichiers") == [["ls", "-la"]]
assert cmd("vérifie l'espace disque") == [["df", "-h"]]
assert cmd("crée un dossier Mes Cours") == [["mkdir", "--", "Mes Cours"]]
for p in ["installer ssh; rm -rf /", "installer ssh-", "installer -y", "installer $(reboot)",
          "installer ssh && reboot", "supprime tout", "gti status", ""]:
    assert t(p) is None, p
print("Tous les tests passent")

# --- IA : contrôle des commandes et échanges avec un faux fournisseur ---
import json, os, stat, tempfile, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
g = runpy.run_path(str(root / "config/includes.chroot_after_packages/usr/local/bin/looy"))
v = g["verifier"]
for c in [[["ss", "-tuln"]], [["du", "-ah", "~"], ["sort", "-rh"], ["head", "-n", "5"]],
          [["sudo", "apt", "install", "vlc"]], [["ip", "-brief", "address"]], [["find", ".", "-name", "*.pdf"]]]:
    assert v(c) is None, (c, v(c))
for c in [[["rm", "-rf", "/"]], [["sudo", "rm", "x"]], [["bash", "-c", "ls"]], [["/bin/rm", "x"]],
          [["find", ".", "-delete"]], [["find", ".", "-exec", "sh"]], [["sudo", "apt", "-oX=1", "update"]],
          [["apt", "--opt", "x", "update"]], [["sort", "--compress-prog=sh"]], [["ss", "-tK"]],
          [["ip", "netns", "exec", "a", "sh"]], [["ls", "\x1b[2K"]], [["mkfs.ext4", "/dev/sda"]],
          [["sudo", "-i"]], [["systemctl", "edit", "ssh"]], [], "ls", [["ls"], "x"]]:
    assert v(c) is not None, c
assert not g["envoyable"](["gti"]) and not g["envoyable"](["exprt", "TOKEN=abc"])
assert g["envoyable"](["quels", "ports", "sont", "ouverts"])
assert not g["url_sure"]("http://exemple.com/v1") and g["url_sure"]("http://localhost:11434/v1")

reponse = json.dumps({"commandes": [["ss", "-tuln"]], "explication": "ports ouverts"})
class Faux(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        self.rfile.read(int(self.headers["Content-Length"]))
        if self.path.endswith("/messages"):
            assert self.headers["x-api-key"] == "k"
            d = {"content": [{"type": "text", "text": "```json\n" + reponse + "\n```"}]}
        else:
            assert self.headers["Authorization"] == "Bearer k"
            d = {"choices": [{"message": {"content": reponse}}]}
        self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(d).encode())
s = HTTPServer(("127.0.0.1", 0), Faux)
threading.Thread(target=s.serve_forever, daemon=True).start()
for genre in ("openai", "anthropic"):
    cfg = {"type": genre, "cle": "k", "modele": "m", "url": f"http://127.0.0.1:{s.server_port}/v1"}
    assert g["demander"](cfg, "quels ports")[0] == [["ss", "-tuln"]]
s.shutdown()
with tempfile.TemporaryDirectory() as d:
    g["enregistrer"].__globals__["CONFIG"] = os.path.join(d, "looy", "ia.json")
    g["enregistrer"]({"cle": "k"})
    assert stat.S_IMODE(os.stat(os.path.join(d, "looy", "ia.json")).st_mode) == 0o600
print("Tests IA : OK")
