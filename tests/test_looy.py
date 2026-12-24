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
