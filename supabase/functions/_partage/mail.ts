/* ══════════════════════════════════════════════════════════════════
   ECG Prépa : habillage commun de tous les mails du site
   « La lettre blanche » (style B), choisi par le propriétaire le
   25 décembre 2026 sur la toile https://claude.ai/artifact/87gx2o8jkuFMUnkujjEm9i

   Utilisé par les fonctions contact, bienvenue, envoyer-mail et
   envoyer-newsletter. Les mails de connexion (confirmation, mot de passe
   oublié), envoyés par Supabase lui-même, ont le même habillage dans
   supabase/emails/ (écrits par outils/mails-connexion.mjs).

   Tableaux et styles en ligne : ce que les messageries acceptent.
   Images en largeur seulement (jamais object-fit, ignoré par beaucoup).
   ══════════════════════════════════════════════════════════════════ */

export const SITE = 'https://ecg-prepa.fr';
const SANS = 'Arial,Helvetica,sans-serif';
const SERIF = "Georgia,'Times New Roman',serif";
const NB = '\u00a0';

export function echapper(s: unknown): string {
  return String(s ?? '').replace(/[&<>"']/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c] as string));
}

/* Texte tapé au clavier : échappé, adresses cliquables, un paragraphe par ligne vide. */
export function texte(corps: string, style = ''): string {
  return String(corps ?? '').trim().split(/\n{2,}/).map((p, i) =>
    `<p style="margin:${i ? 16 : 0}px 0 0;font-family:${SANS};font-size:17px;line-height:1.6;color:#3a3936;${style}">` +
    echapper(p).replace(/https?:\/\/[^\s<]+[^\s<.,;:!?)]/g, (u) => `<a href="${u}" style="color:#8a6416;word-break:break-word">${u}</a>`)
      .replace(/\n/g, '<br>') + '</p>').join('');
}

export function titre(t: string, lien = '', taille = 38): string {
  const x = echapper(t);
  return `<h1 class="t" style="margin:0;font-family:${SERIF};font-size:${taille}px;line-height:1.15;font-weight:bold;color:#111111">` +
    (lien ? `<a href="${echapper(lien)}" style="color:#111111;text-decoration:none">${x}</a>` : x) + '</h1>';
}

export function bouton(libelle: string, lien: string): string {
  return `<a href="${echapper(lien)}" style="display:inline-block;margin:0 8px 8px 0;background:#111111;color:#ffffff;font-family:${SANS};` +
    `font-size:16px;font-weight:bold;line-height:20px;padding:16px 30px;border-radius:26px;text-decoration:none">${echapper(libelle)}</a>`;
}

export function image(src: string, alt: string, lien = ''): string {
  const i = `<img src="${echapper(src)}" alt="${echapper(alt)}" width="552" style="display:block;width:100%;height:auto;border:0">`;
  return lien ? `<a href="${echapper(lien)}">${i}</a>` : i;
}

/* Une ligne de tableau de la lettre : contenu et espace au-dessus. */
export function bloc(html: string, haut = 28): string {
  return `<tr><td class="b" style="padding:${haut}px 24px 0">${html}</td></tr>`;
}

function rangees(lignes: string): string {
  return `<table role="presentation" width="100%" cellpadding="0" cellspacing="0">${lignes}</table>`;
}
const HAUT = 'border-top:1px solid #e6e4de;vertical-align:top;';

/* Liste numérotée [titre, phrase, lien] */
export function liste(l: [string, string, string][]): string {
  return rangees(l.map(([t, x, u], i) =>
    `<tr><td width="46" style="${HAUT}padding:18px 0;font-family:${SERIF};font-size:28px;line-height:1;color:#8a6416">${i + 1}</td>` +
    `<td style="${HAUT}padding:18px 0;font-family:${SANS}"><a href="${echapper(u)}" style="font-size:17px;font-weight:bold;line-height:1.35;color:#111111;text-decoration:none">${echapper(t)}</a>` +
    `<div style="margin-top:4px;font-size:15px;line-height:1.5;color:#6b6a65">${echapper(x)}</div></td></tr>`).join(''));
}

/* Lignes « intitulé : valeur » (la valeur est du HTML déjà échappé) */
export function infos(l: [string, string][]): string {
  return rangees(l.map(([a, b]) =>
    `<tr><td width="110" style="${HAUT}padding:10px 0;font-family:${SANS};font-size:15px;color:#6b6a65">${echapper(a)}</td>` +
    `<td style="${HAUT}padding:10px 0;font-family:${SANS};font-size:15px;color:#111111">${b}</td></tr>`).join(''));
}

export type Article = { pays: string; titre: string; image: string; lien: string };

export function articles(l: Article[]): string {
  return `<div style="font-family:${SERIF};font-size:22px;font-weight:bold;color:#111111;margin-bottom:14px">Et aussi en ce moment</div>` +
    rangees(l.map((a) =>
      `<tr><td width="132" style="${HAUT}padding:18px 0"><a href="${echapper(a.lien)}"><img src="${echapper(a.image)}" alt="" width="132" style="display:block;width:132px;height:auto;border:0"></a></td>` +
      `<td style="${HAUT}padding:18px 0 18px 18px"><div style="font-family:${SANS};font-size:14px;font-weight:bold;color:#8a6416">${echapper(a.pays)}</div>` +
      `<a href="${echapper(a.lien)}" style="display:block;margin-top:3px;font-family:${SERIF};font-size:18px;line-height:1.3;font-weight:bold;color:#111111;text-decoration:none">${echapper(a.titre)}</a></td></tr>`).join(''));
}

/* La lettre entière. o.etiquette : à droite du logo ; o.apercu : la ligne grise des boîtes de réception ;
   o.blocs : bloc(…) ; o.pied : phrase du bas ; o.liens : [libellé, adresse]. */
export function lettre(o: { objet: string; etiquette: string; apercu?: string; blocs: string[]; pied: string; liens: [string, string][] }): string {
  const liens = o.liens.map(([t, u]) => `<a href="${u}" style="color:#6b6a65">${echapper(t)}</a>`).join(' &nbsp; ');
  return `<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light">
<title>${echapper(o.objet)}</title>
<style>@media (max-width:480px){.b{padding-left:22px!important;padding-right:22px!important}.t{font-size:29px!important}}</style></head>
<body style="margin:0;padding:0;background:#ffffff">
${o.apercu ? `<div style="display:none;max-height:0;overflow:hidden">${echapper(o.apercu)}</div>\n` : ''}<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ffffff"><tr><td align="center" style="padding:24px 0">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#ffffff;text-align:left">
<tr><td class="b" style="padding:12px 24px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td style="font-family:${SERIF};font-size:24px;font-weight:bold"><a href="${SITE}" style="color:#111111;text-decoration:none">ECG${NB}Prépa</a></td>
<td align="right" style="font-family:${SANS};font-size:14px;color:#6b6a65">${echapper(o.etiquette)}</td></tr></table></td></tr>
${o.blocs.join('\n')}
<tr><td class="b" style="padding:34px 24px 20px"><div style="border-top:1px solid #e6e4de;padding-top:20px;font-family:${SANS};font-size:13px;line-height:1.6;color:#6b6a65">${o.pied}${liens ? '<br>' + liens : ''}</div></td></tr>
</table></td></tr></table>
</body></html>`;
}

const AIDE: [string, string][] = [['Aide et contact', SITE + '/contact.html'], ['Confidentialité', SITE + '/confidentialite.html']];

/* ─── Bienvenue ─── corps : texte du modèle « bienvenue » (table modeles_mail). */
export function mailBienvenue(prenom: string, corps: string, objet: string): string {
  return lettre({
    objet, etiquette: 'Bienvenue', apercu: 'Ton compte est ouvert. Voici par où commencer.',
    blocs: [
      bloc(titre(prenom ? `Bienvenue, ${prenom}.` : 'Bienvenue.')),
      bloc(texte(corps), 16),
      bloc(bouton('Entrer sur le site', SITE + '/index.html'), 26),
      bloc(image(SITE + '/images/mail-bienvenue.jpg', 'L’École d’Athènes, fresque de Raphaël'), 22),
      bloc(liste([
        ['Débloque 3 contenus Premium', 'Ils sont à toi chaque mois, au choix, et ils restent ouverts pour toujours.', SITE + '/cours-ecg.html'],
        ['Lance tes flashcards', 'Commencées sur ton ordinateur, reprises sur ton téléphone.', SITE + '/flashcards/index.html'],
        ['Choisis tes newsletters', 'L’actu du monde et de tes langues, en une page.', SITE + '/newsletter.html']
      ]), 34)
    ],
    pied: `Une question, une erreur${NB}? Réponds simplement à ce mail.`, liens: AIDE
  });
}

/* ─── Message écrit depuis l'admin ─── un bouton selon le modèle. */
const BOUTONS: Record<string, [string, string]> = {
  'retour': ['Reprendre mes cours', SITE + '/cours-ecg.html'],
  'compte-valide': ['Me connecter', SITE + '/login.html#connexion'],
  'nouveautes': ['Voir les nouveautés', SITE + '/nouveautes.html']
};
export function mailMessage(objet: string, corps: string, modele = ''): string {
  const b = BOUTONS[modele];
  return lettre({
    objet, etiquette: 'Message',
    blocs: [bloc(titre(objet)), bloc(texte(corps), 24)].concat(b ? [bloc(bouton(b[0], b[1]), 26)] : []),
    pied: 'Tu reçois ce message parce que tu as un compte sur ECG Prépa. Tu peux y répondre directement.', liens: AIDE
  });
}

/* ─── Formulaire de contact, pour le propriétaire ─── */
export function mailContact(motif: string, email: string, message: string, quand: string): string {
  return lettre({
    objet: motif, etiquette: 'Contact', apercu: message.slice(0, 120),
    blocs: [
      bloc(titre(motif, '', 32)),
      bloc(`<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="background:#f6f5f1;border-radius:14px;padding:24px 26px">${texte(message, 'color:#111111')}</td></tr></table>`, 24),
      bloc(infos([['De', `<a href="mailto:${echapper(email)}" style="color:#8a6416">${echapper(email)}</a>`], ['Reçu le', echapper(quand)]]), 22),
      bloc(bouton('Répondre', `mailto:${email}?subject=${encodeURIComponent('ECG Prépa : ' + motif)}`), 24)
    ],
    pied: 'Envoyé depuis le formulaire de contact. Toi seul reçois ce mail.', liens: [['Espace administrateur', SITE + '/admin.html']]
  });
}

/* ─── Newsletter ─── la une et trois articles, pris sur le site. */
export function mailNewsletter(o: {
  objet: string; titre: string; etiquette: string; corps: string; pieces: { nom: string; lien: string }[]; articles: Article[];
}): string {
  const [une, ...autres] = o.articles;
  const boutons = o.pieces.filter((p) => p.lien).map((p) =>
    bouton(o.pieces.length === 1 ? 'Ouvrir le PDF' : p.nom.replace(/\.pdf$/i, ''), p.lien)).join('');
  const b: string[] = [];
  if (une) {
    b.push(bloc(image(une.image, une.titre, une.lien)));
    b.push(bloc(`<div style="font-family:${SANS};font-size:15px;font-weight:bold;color:#8a6416;margin-bottom:10px">${echapper(une.pays)}</div>` + titre(une.titre, une.lien, 32)));
  } else b.push(bloc(titre(o.titre)));
  b.push(bloc(texte(o.corps), 18));
  if (boutons) b.push(bloc(boutons, 26));
  if (autres.length) b.push(bloc(articles(autres), 34));
  return lettre({
    objet: o.objet, etiquette: o.etiquette, apercu: une ? une.titre : '', blocs: b,
    pied: 'Tu reçois cette lettre parce que tu l’as choisie sur ECG Prépa.',
    liens: [['Changer mes rubriques', SITE + '/newsletter.html'], ['Me désinscrire', SITE + '/desinscription.html']]
  });
}

/* Derniers articles d'une édition, lus dans ACTU_DATA (tous-<code>.html). [] si la page est illisible. */
export function lireArticles(html: string, code: string, n = 4): Article[] {
  const debut = html.indexOf('ACTU_DATA');
  if (debut === -1) return [];
  const base = `${SITE}/actualites/${code}/`;
  return (html.slice(debut).match(/\{[^{}]*?externalUrl:[^{}]*?\}/g) ?? []).slice(0, n).map((b) => {
    const v = (k: string) => {
      const m = b.match(new RegExp(`\\b${k}:\\s*(?:'((?:\\\\.|[^'\\\\])*)'|"((?:\\\\.|[^"\\\\])*)")`));
      return m ? (m[1] ?? m[2]).replace(/\\u([0-9a-f]{4})/gi, (_, h) => String.fromCharCode(parseInt(h, 16))).replace(/\\(.)/g, '$1') : '';
    };
    return { pays: v('pays'), titre: v('cardTitle').replace(new RegExp('^' + v('pays').replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*:\\s*(.)'), (_, c) => c.toUpperCase()),
      image: base + v('image'), lien: base + v('externalUrl') };
  }).filter((a) => a.titre && !a.lien.endsWith('/') && !a.image.endsWith('/'));
}
const EDITIONS = ['monde', 'en', 'es', 'de', 'fr'];
export async function derniersArticles(rubriques: string[]): Promise<Article[]> {
  const code = EDITIONS.find((c) => rubriques.includes(c));
  if (!code) return [];
  try {
    const r = await fetch(`${SITE}/actualites/${code}/tous-${code}.html`, { signal: AbortSignal.timeout(8000) });
    return r.ok ? lireArticles(await r.text(), code) : [];
  } catch { return []; }
}
