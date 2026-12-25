/* ══════════════════════════════════════════════════════════════════
   ECG Prépa — Fonction Edge « envoyer-newsletter »   [version Brevo]

   Déploiement :
     supabase functions deploy envoyer-newsletter

   Secrets à vérifier (Supabase → Edge Functions → Secrets) :
     BREVO_API_KEY     déjà présent — rien à refaire
     MAIL_EXPEDITEUR   déjà présent — l'adresse d'envoi
     MAIL_NOM          déjà présent — le nom affiché
     MAIL_REPONSE      déjà présent — l'adresse de réponse (facultatif)
   SUPABASE_URL, SUPABASE_ANON_KEY et SUPABASE_SERVICE_ROLE_KEY sont
   fournies automatiquement par la plateforme.

   Ce que fait la fonction :
     1. vérifie que l'appelant est bien administrateur (c'est la
        fonction SQL newsletter_destinataires qui tranche) ;
     2. récupère elle-même les adresses : le navigateur n'a jamais
        à envoyer une liste d'e-mails ;
     3. lit les PDF dans le bucket privé et les joint au message ;
     4. envoie par paquets, en personnalisant chaque exemplaire
        grâce aux « messageVersions » de Brevo ;
     5. consigne l'envoi dans newsletters_envoyees.
   ══════════════════════════════════════════════════════════════════ */

import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';
import { type Article, derniersArticles, mailNewsletter } from '../_partage/mail.ts';

const EN_TETES = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Content-Type': 'application/json'
};

const BREVO_API_KEY   = Deno.env.get('BREVO_API_KEY') ?? '';
const MAIL_EXPEDITEUR = Deno.env.get('MAIL_EXPEDITEUR') ?? '';
const MAIL_NOM        = Deno.env.get('MAIL_NOM') ?? 'ECG Prépa';
const MAIL_REPONSE    = Deno.env.get('MAIL_REPONSE') ?? '';
const SUPABASE_URL    = Deno.env.get('SUPABASE_URL') ?? '';
const ANON_KEY        = Deno.env.get('SUPABASE_ANON_KEY') ?? '';
const SERVICE_KEY     = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') ?? '';

const BREVO_URL = 'https://api.brevo.com/v3/smtp/email';

/* Poids cumulé au-delà duquel on n'attache plus rien : Brevo accepte
   jusqu'à 25 Mo, mais les boîtes des destinataires rejettent bien
   avant. Les liens de téléchargement prennent alors le relais. */
const TAILLE_MAX_PJ = 4 * 1024 * 1024;

/* Brevo accepte au maximum 2000 destinataires par appel, toutes
   versions confondues. On reste large en dessous : la charge
   contient aussi le PDF encodé. */
const PAR_PAQUET = 100;

/* À droite du logo, selon la première rubrique visée. */
const ETIQUETTES: Record<string, string> = {
  monde: 'Newsletter mondiale', en: 'Newsletter anglophone', es: 'Newsletter hispanophone',
  de: 'Newsletter germanophone', fr: 'Newsletter francophone', nouveautes: 'Nouveautés du site'
};

interface Destinataire {
  id: string; email: string; prenom: string; nom: string; rubriques: string[];
}

interface Piece {
  chemin: string; lien: string; nom: string; taille?: number;
}

/* ─── Petits utilitaires ────────────────────────────────────── */

function reponse(corps: unknown, code = 200) {
  return new Response(JSON.stringify(corps), { status: code, headers: EN_TETES });
}

/* L'expéditeur, tel que Brevo l'attend : { name, email }.
   Deux écritures possibles selon la façon dont tes secrets sont
   remplis, les deux sont acceptées ici :
     • MAIL_EXPEDITEUR = contact@ecg-prepa.fr  +  MAIL_NOM = ECG Prépa
     • MAIL_EXPEDITEUR = ECG Prépa <contact@ecg-prepa.fr>          */
function expediteur() {
  const m = MAIL_EXPEDITEUR.match(/^\s*(.*?)\s*<\s*([^>]+)\s*>\s*$/);
  if (m) return { name: (m[1].replace(/^"|"$/g, '') || MAIL_NOM), email: m[2].trim() };
  return { name: MAIL_NOM, email: MAIL_EXPEDITEUR.trim() };
}

/* L'adresse à laquelle atterrissent les réponses. Si MAIL_REPONSE
   n'est pas renseigné, on répond à l'expéditeur. */
function repondreA() {
  const de = expediteur();
  if (!MAIL_REPONSE) return de;
  const m = MAIL_REPONSE.match(/^\s*(.*?)\s*<\s*([^>]+)\s*>\s*$/);
  if (m) return { name: (m[1].replace(/^"|"$/g, '') || de.name), email: m[2].trim() };
  return { name: de.name, email: MAIL_REPONSE.trim() };
}

function fusionner(texte: string, u: Destinataire, ctx: Record<string, string>) {
  const valeurs: Record<string, string> = {
    prenom: u.prenom || u.nom || 'à toi',
    nom: u.nom || '',
    email: u.email || '',
    ...ctx
  };
  return String(texte || '').replace(/\{\{\s*([a-z]+)\s*\}\}/gi, (tout, cle) => {
    const v = valeurs[String(cle).toLowerCase()];
    return v === undefined ? tout : v;
  });
}

/* Conversion d'un fichier binaire en base64, par tranches :
   une conversion d'un seul bloc ferait déborder la pile. */
function base64(octets: Uint8Array) {
  let brut = '';
  const pas = 0x8000;
  for (let i = 0; i < octets.length; i += pas) {
    brut += String.fromCharCode(...octets.subarray(i, i + pas));
  }
  return btoa(brut);
}

function attendre(ms: number) {
  return new Promise((r) => setTimeout(r, ms));
}

/* ─── Envoi d'un paquet ─────────────────────────────────────────
   Brevo permet d'envoyer plusieurs exemplaires personnalisés en un
   seul appel : une « version » par destinataire, et la pièce jointe
   déclarée une seule fois pour tout le paquet. Chacun reçoit un
   message individuel, personne ne voit les autres adresses. */
async function envoyerPaquet(
  paquet: Destinataire[],
  objet: string,
  corps: string,
  ctx: Record<string, string>,
  pieces: Piece[],
  jointes: { name: string; content: string }[],
  articles: Article[]
) {
  const de = expediteur();

  /* La version texte doit porter les liens elle aussi : si le message
     ne contient pas déjà {{lien}}, on les ajoute en bas. */
  const rappel = pieces.length
    ? '\n\n' + (pieces.length === 1 ? 'Télécharger : ' : 'Télécharger :\n') +
      pieces.map((p) => `${p.nom} : ${p.lien}`).join('\n')
    : '';

  const versions = paquet.map((u) => {
    const o = fusionner(objet, u, ctx);
    const c = fusionner(corps, u, ctx);
    const texteComplet = c.includes('http') ? c : c + rappel;
    return {
      to: [{ email: u.email, name: `${u.prenom} ${u.nom}`.trim() || u.email }],
      subject: o,
      htmlContent: mailNewsletter({ objet: o, titre: ctx.titre || o, etiquette: ctx.etiquette, corps: c, pieces, articles }),
      textContent: texteComplet
    };
  });

  const charge: Record<string, unknown> = {
    sender: de,
    replyTo: repondreA(),
    subject: fusionner(objet, paquet[0], ctx),   /* objet de repli */
    htmlContent: versions[0].htmlContent,        /* contenu de repli */
    messageVersions: versions
  };
  if (jointes.length) charge.attachment = jointes;

  for (let essai = 0; essai < 2; essai++) {
    const r = await fetch(BREVO_URL, {
      method: 'POST',
      headers: {
        'api-key': BREVO_API_KEY,
        'accept': 'application/json',
        'content-type': 'application/json'
      },
      body: JSON.stringify(charge)
    });

    if (r.ok) return { ok: true };

    /* Trop d'appels d'un coup : on souffle et on retente une fois. */
    if (r.status === 429 && essai === 0) { await attendre(1500); continue; }

    let detail = '';
    try { detail = JSON.stringify(await r.json()); } catch { detail = await r.text(); }
    return { ok: false, erreur: `${r.status} ${detail}`.slice(0, 300) };
  }
  return { ok: false, erreur: 'limite de débit atteinte' };
}

/* ─── Point d'entrée ────────────────────────────────────────── */
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: EN_TETES });
  if (req.method !== 'POST') return reponse({ erreur: 'Méthode non acceptée.' }, 405);

  if (!BREVO_API_KEY) {
    return reponse({ erreur: 'La clé BREVO_API_KEY n\'est pas renseignée dans les secrets.' }, 500);
  }

  const jeton = req.headers.get('Authorization') ?? '';
  if (!jeton) return reponse({ erreur: 'Session absente.' }, 401);

  let corpsRequete: any;
  try { corpsRequete = await req.json(); }
  catch { return reponse({ erreur: 'Requête illisible.' }, 400); }

  const rubriques: string[] = corpsRequete.rubriques || [];
  const objet: string   = String(corpsRequete.objet || '').trim();
  const texte: string   = String(corpsRequete.corps || '').trim();
  const titre: string   = String(corpsRequete.titre || objet).trim();
  const joindre: boolean   = corpsRequete.joindre !== false;

  /* Plusieurs PDF peuvent accompagner une même lettre. L'ancienne
     écriture à un seul fichier reste acceptée. */
  const pieces: Piece[] = Array.isArray(corpsRequete.fichiers) && corpsRequete.fichiers.length
    ? corpsRequete.fichiers.map((f: any) => ({
        chemin: String(f.chemin || ''),
        lien:   String(f.lien || ''),
        nom:    String(f.nom || 'lettre.pdf'),
        taille: Number(f.taille || 0)
      })).filter((f: Piece) => f.chemin)
    : (corpsRequete.chemin
        ? [{ chemin: String(corpsRequete.chemin), lien: String(corpsRequete.lien || ''),
             nom: String(corpsRequete.nomFichier || 'lettre.pdf') }]
        : []);
  const essai: boolean     = !!corpsRequete.essai;

  if (!rubriques.length) return reponse({ erreur: 'Aucune rubrique visée.' }, 400);
  if (!objet || !texte)  return reponse({ erreur: 'Objet ou message manquant.' }, 400);

  /* Client « au nom de l'appelant » : les règles RLS s'appliquent. */
  const utilisateur = createClient(SUPABASE_URL, ANON_KEY, {
    global: { headers: { Authorization: jeton } }
  });

  const { data: moi } = await utilisateur.auth.getUser();
  if (!moi?.user) return reponse({ erreur: 'Session invalide.' }, 401);

  /* La fonction SQL refuse elle-même si l'appelant n'est pas admin. */
  const { data: liste, error: errListe } =
    await utilisateur.rpc('newsletter_destinataires', { p_rubriques: rubriques });

  if (errListe) {
    const m = String(errListe.message || '');
    if (/non_autorise/.test(m)) return reponse({ erreur: 'Action réservée aux administrateurs.' }, 403);
    return reponse({ erreur: m }, 400);
  }

  let destinataires: Destinataire[] = (liste ?? []) as Destinataire[];

  /* Essai : on n'écrit qu'à l'administrateur qui a cliqué. */
  if (essai) {
    destinataires = [{
      id: moi.user.id,
      email: moi.user.email ?? '',
      prenom: String(moi.user.user_metadata?.prenom ?? ''),
      nom: String(moi.user.user_metadata?.nom ?? ''),
      rubriques
    }];
  }

  const total = destinataires.length;
  if (!total) return reponse({ destinataires: 0, envoyes: 0, echecs: [] });

  /* ─── Les pièces jointes, lues une seule fois pour tout l'envoi ── */
  const jointes: { name: string; content: string }[] = [];
  if (joindre && pieces.length) {
    const service = createClient(SUPABASE_URL, SERVICE_KEY);
    let cumul = 0;

    for (const p of pieces) {
      const { data: fichier, error: errFichier } =
        await service.storage.from('newsletters').download(p.chemin);

      if (errFichier) {
        return reponse({ erreur: `« ${p.nom} » introuvable dans le dossier « newsletters ».` }, 400);
      }
      const octets = new Uint8Array(await fichier.arrayBuffer());
      cumul += octets.length;

      /* Dès que le cumul dépasse la limite, on renonce à joindre
         quoi que ce soit : mieux vaut tout en lien qu'un envoi
         à moitié complet. Les boutons restent dans le message. */
      if (cumul > TAILLE_MAX_PJ) { jointes.length = 0; break; }

      jointes.push({ name: p.nom, content: base64(octets) });
    }
  }

  /* ─── L'envoi, par paquets ────────────────────────────────── */
  /* {{lien}} vaut l'adresse du PDF s'il n'y en a qu'un, la liste
     « nom : adresse » s'il y en a plusieurs. */
  const lien = pieces.length === 1
    ? pieces[0].lien
    : pieces.map((p) => `${p.nom} : ${p.lien}`).join('\n');

  const ctx: Record<string, string> = {
    site: 'ECG Prépa',
    titre,
    etiquette: ETIQUETTES[rubriques.find((r) => ETIQUETTES[r]) ?? ''] ?? 'Newsletter',
    lien,
    date: new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })
  };

  /* La une et trois autres articles, pris dans les derniers du site (première édition visée).
     Site illisible ou rubrique sans édition : la lettre part avec son titre, sans photo. */
  const articles = await derniersArticles(rubriques);

  let envoyes = 0;
  const echecs: { email: string; erreur: string }[] = [];

  for (let i = 0; i < destinataires.length; i += PAR_PAQUET) {
    const paquet = destinataires.slice(i, i + PAR_PAQUET);
    const r = await envoyerPaquet(paquet, objet, texte, ctx, pieces, jointes, articles);

    if (r.ok) {
      envoyes += paquet.length;
    } else {
      /* Brevo répond pour le paquet entier : si l'appel échoue,
         on note chaque destinataire concerné. */
      paquet.forEach((u) => echecs.push({ email: u.email, erreur: r.erreur ?? 'erreur inconnue' }));
    }
    if (i + PAR_PAQUET < destinataires.length) await attendre(400);
  }

  /* ─── Trace de l'envoi ────────────────────────────────────── */
  if (!essai) {
    try {
      const service = createClient(SUPABASE_URL, SERVICE_KEY);
      await service.from('newsletters_envoyees').insert({
        rubriques,
        titre,
        objet,
        fichier: pieces.length === 1 ? pieces[0].chemin : null,
        fichiers: pieces.map((p) => p.chemin),
        destinataires: total,
        envoyes,
        echecs: echecs.length,
        par: moi.user.email ?? null
      });
    } catch { /* l'historique n'est pas critique */ }
  }

  return reponse({ destinataires: total, envoyes, echecs, piecesjointes: jointes.length });
});
