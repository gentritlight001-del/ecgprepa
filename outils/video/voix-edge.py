#!/usr/bin/env python3
"""Voix off gratuite « Rémy » (Microsoft Edge, fr-FR-RemyMultilingualNeural) pour les vidéos.

Même texte que voix.py (un bloc [N] par écran, lignes # = commentaires) et mêmes fichiers de sortie
(ecran-NNN.wav, voix.json, mots.json), lus par generer.py --voix et voix.py poser :

  python3 outils/video/voix-edge.py <texte-voix.txt> --dossier <scratchpad>/voix [--ecrans 1-20] [--debit +4%]

Le service renvoie l'instant de chaque mot (WordBoundary) : pas besoin de Whisper pour mots.json.
Un écran dont le texte n'a pas changé n'est pas refait (MP3 gardés dans <dossier>/brut).
Dépendance : pip install edge-tts. Derrière le proxy de la session, le certificat est celui de /root/.ccr/ca-bundle.crt.
"""
import argparse, asyncio, hashlib, json, os, ssl, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from voix import lire_texte, plage, duree  # noqa: E402

VOIX = 'fr-FR-RemyMultilingualNeural'


async def dire(texte, mp3, debit):
    import edge_tts
    import edge_tts.communicate as ec
    ca = '/root/.ccr/ca-bundle.crt'
    if os.path.exists(ca):
        ec._SSL_CTX = ec.SSL_CTX = ssl.create_default_context(cafile=ca)  # nom selon la version d'edge-tts
    c = edge_tts.Communicate(texte, VOIX, rate=debit, boundary='WordBoundary')
    mots = []
    with open(mp3, 'wb') as f:
        async for m in c.stream():
            if m['type'] == 'audio':
                f.write(m['data'])
            elif m['type'] == 'WordBoundary':
                mots.append([m['text'], round(m['offset'] / 1e7, 2)])
    return mots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('texte'); ap.add_argument('--dossier', required=True)
    ap.add_argument('--ecrans'); ap.add_argument('--debit', default='+4%')
    a = ap.parse_args()
    textes = lire_texte(a.texte); ecrans = plage(a.ecrans, textes)
    dos = Path(a.dossier); brut = dos / 'brut'; brut.mkdir(parents=True, exist_ok=True)
    jv, jm = dos / 'voix.json', dos / 'mots.json'
    durees = json.loads(jv.read_text()) if jv.exists() else {}
    mots = json.loads(jm.read_text()) if jm.exists() else {}
    for n in ecrans:
        mp3, sha, mj = brut / f'ecran-{n:03d}.mp3', brut / f'ecran-{n:03d}.sha1', brut / f'ecran-{n:03d}.mots.json'
        emp = hashlib.sha1(f'{VOIX}|{a.debit}|{textes[n]}'.encode()).hexdigest()
        if not (mp3.exists() and sha.exists() and sha.read_text() == emp and mj.exists()):
            for essai in range(4):
                try:
                    m = asyncio.run(dire(textes[n], mp3, a.debit)); break
                except Exception as e:  # coupure réseau : on réessaie
                    print(f'écran {n} : {e}, nouvel essai'); m = None
            if m is None:
                sys.exit(f'écran {n} : la synthèse a échoué')
            mj.write_text(json.dumps(m, ensure_ascii=False)); sha.write_text(emp)
            print(f'écran {n} : {len(textes[n])} caractères')
        wav = dos / f'ecran-{n:03d}.wav'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(mp3), '-ar', '48000', '-ac', '2', str(wav)], check=True)
        durees[str(n)] = round(duree(wav), 3)
        mots[str(n)] = json.loads(mj.read_text())
    jv.write_text(json.dumps(durees, sort_keys=True)); jm.write_text(json.dumps(mots, ensure_ascii=False))
    print(f'voix de {len(durees)} écrans : {sum(durees.values()) / 60:.1f} min')


if __name__ == '__main__':
    main()
