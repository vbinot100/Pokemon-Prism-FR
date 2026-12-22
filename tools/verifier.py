#!/usr/bin/env python3
"""Vérifie les empreintes des trois fichiers connus, sans écriture."""
import argparse
import hashlib
import pathlib
import struct
import zlib

ATTENDUS = {
    "base": (2097152, "2E883C15", "dea0729edbc5923f1af1fbd9c79e56cd7ff255642bca12f7fb146d506196077d"),
    "patch": (555994, None, "cfb59a9166649be94c80231096d43a8bf4e1b7af19ea70e0d9ed200a6c769f58"),
    "resultat": (2097152, "BCB065A1", "0ef0d9008599c500a6a5f51eeeb7b57765349eab94d656c4a9f67ff78df3bb39"),
}

def crc(data):
    return f"{zlib.crc32(data):08X}"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for nom in ATTENDUS:
        parser.add_argument("--" + nom, type=pathlib.Path)
    args = parser.parse_args()
    if not any(vars(args).values()):
        parser.error("Indiquer au moins un fichier.")
    succes = True
    for nom, chemin in vars(args).items():
        if chemin is None:
            continue
        try:
            contenu = chemin.read_bytes()
        except OSError as err:
            print(f"{nom}: ERREUR : {err}")
            succes = False
            continue
        taille, crc_attendu, sha = ATTENDUS[nom]
        ok = len(contenu) == taille and hashlib.sha256(contenu).hexdigest() == sha
        if crc_attendu is not None:
            ok = ok and crc(contenu) == crc_attendu
        else:
            if len(contenu) < 16 or contenu[:4] != b"BPS1":
                ok = False
            else:
                source, resultat, patch = (f"{i:08X}" for i in struct.unpack("<III", contenu[-12:]))
                ok = ok and (source, resultat, patch) == ("2E883C15", "BCB065A1", "62D50887")
                ok = ok and crc(contenu[:-4]) == patch
        print(f"{nom}: {'OK' if ok else 'NON CONFORME'}")
        succes = succes and ok
    return 0 if succes else 1

if __name__ == "__main__":
    raise SystemExit(main())
