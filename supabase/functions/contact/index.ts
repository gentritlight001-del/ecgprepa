/* ══════════════════════════════════════════════════════════════════
   ECG Prépa — Formulaire de contact (contact.html)
   Déploiement : nom de fonction « contact », Verify JWT DÉSACTIVÉ
   (la page est publique : la clé publishable du site n'est pas un JWT).

   1. vérifie le message (champ piège anti-robots, longueurs, limites
      d'envoi par adresse et par heure) ;
   2. l'enregistre dans la table messages_contact ;
   3. l'envoie par mail au propriétaire, avec « Répondre » réglé sur
      l'adresse de l'élève : on lui répond directement depuis sa boîte.
      Seul le compte du propriétaire reçoit le mail, jamais les autres
      administrateurs (demande du propriétaire, 25 décembre 2026).

   Variables (Edge Functions → Secrets) :
     MAIL_EXPEDITEUR, MAIL_NOM, BREVO_API_KEY ou RESEND_API_KEY
                            déjà en place (fonctions envoyer-mail, bienvenue)
   ══════════════════════════════════════════════════════════════════ */

import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';
import { mailContact } from '../_partage/mail.ts';

const SUPABASE_URL   = Deno.env.get('SUPABASE_URL')!;
const SERVICE_KEY    = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const EXPEDITEUR     = Deno.env.get('MAIL_EXPEDITEUR') ?? 'contact@ecg-prepa.fr';
const NOM_EXPEDITEUR = Deno.env.get('MAIL_NOM') ?? 'ECG Prépa';
const RESEND         = Deno.env.get('RESEND_API_KEY');
const BREVO          = Deno.env.get('BREVO_API_KEY');
/* Compte du propriétaire (le même que dans cp_est_admin, cours-particuliers.sql) :
   son adresse est lue dans la table profils. */
const PROPRIETAIRE   = '25e428c1-ca4f-4899-bd09-d9e6c803bf82';

const MAX_PAR_ADRESSE = 3;    // messages par adresse en 15 minutes
const MAX_PAR_HEURE   = 40;   // messages au total en une heure

const entetes = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Content-Type': 'application/json'
};
const reponse = (corps: unknown, code = 200) =>
  new Response(JSON.stringify(corps), { status: code, headers: entetes });

const EMAIL_OK = /^[^\s@<>",;]+@[^\s@<>",;]+\.[a-z]{2,}$/i;

async function envoyerResend(a: string[], repondre: string, objet: string, html: string, texte: string) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: `${NOM_EXPEDITEUR} <${EXPEDITEUR}>`, to: a, reply_to: repondre,
      subject: objet, html, text: texte
    })
  });
  if (!r.ok) throw new Error(`Resend ${r.status} : ${(await r.text()).slice(0, 300)}`);
}

async function envoyerBrevo(a: string[], repondre: string, objet: string, html: string, texte: string) {
  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': BREVO!, 'Content-Type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({
      sender: { email: EXPEDITEUR, name: `${NOM_EXPEDITEUR} · Contact` },
      to: a.map((email) => ({ email })), replyTo: { email: repondre },
      subject: objet, htmlContent: html, textContent: texte
    })
  });
  if (!r.ok) throw new Error(`Brevo ${r.status} : ${(await r.text()).slice(0, 300)}`);
}

const expedier = RESEND ? envoyerResend : BREVO ? envoyerBrevo : null;

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: entetes });
  if (req.method !== 'POST') return reponse({ erreur: 'Méthode non autorisée.' }, 405);

  let c: { motif?: string; email?: string; message?: string; page_origine?: string; site?: string };
  try { c = await req.json(); } catch { return reponse({ erreur: 'Requête illisible.' }, 400); }

  /* Champ piège : invisible pour un humain, rempli par les robots. */
  if (c.site) return reponse({ ok: true });

  const motif   = String(c.motif ?? '').trim().slice(0, 120) || 'Autre demande';
  const email   = String(c.email ?? '').trim().slice(0, 200);
  const message = String(c.message ?? '').trim();
  const page    = String(c.page_origine ?? '').trim().slice(0, 200);

  if (!EMAIL_OK.test(email)) return reponse({ erreur: 'Adresse e-mail invalide.' }, 400);
  if (message.length < 2)    return reponse({ erreur: 'Le message est vide.' }, 400);
  if (message.length > 6000) return reponse({ erreur: 'Message trop long (6 000 caractères au plus).' }, 400);

  const service = createClient(SUPABASE_URL, SERVICE_KEY, { auth: { persistSession: false } });

  /* Limites d'envoi. */
  const il15 = new Date(Date.now() - 15 * 60e3).toISOString();
  const il60 = new Date(Date.now() - 60 * 60e3).toISOString();
  const [{ count: parAdresse }, { count: parHeure }] = await Promise.all([
    service.from('messages_contact').select('id', { count: 'exact', head: true }).ilike('email', email).gte('cree_le', il15),
    service.from('messages_contact').select('id', { count: 'exact', head: true }).gte('cree_le', il60)
  ]);
  if ((parAdresse ?? 0) >= MAX_PAR_ADRESSE || (parHeure ?? 0) >= MAX_PAR_HEURE) {
    return reponse({ erreur: 'Trop de messages d\'un coup : réessaie dans un quart d\'heure.' }, 429);
  }

  /* 1. Enregistrement (le message n'est jamais perdu). */
  const { error: errIns } = await service.from('messages_contact')
    .insert({ motif, email, message, page_origine: page || null });
  if (errIns) return reponse({ erreur: 'Enregistrement impossible.' }, 500);

  /* 2. Mail au propriétaire. */
  const { data: proprio } = await service.from('profils').select('email').eq('id', PROPRIETAIRE).maybeSingle();
  const a: string[] = proprio?.email ? [proprio.email] : [];

  const quand = new Date().toLocaleString('fr-FR', { timeZone: 'Europe/Paris', dateStyle: 'long', timeStyle: 'short' });
  const objet = `[Contact] ${motif} · ${email}`;
  const texte = `Motif : ${motif}\nDe : ${email}\nReçu le : ${quand}${page ? ' · depuis ' + page : ''}\n\n${message}\n\n(« Répondre » écrit directement à ${email}.)`;

  let mail = false, erreur = '';
  if (!a.length) {
    erreur = 'Adresse du propriétaire introuvable.';
  } else if (expedier) {
    try { await expedier(a, email, objet, mailContact(motif, email, message, quand), texte); mail = true; }
    catch (e) { erreur = String((e as Error).message ?? e).slice(0, 500); }
  } else {
    erreur = 'Aucun service d\'envoi configuré.';
  }

  await service.from('mails_envoyes').insert((a.length ? a : ['propriétaire']).map((d) => ({
    destinataire: d, modele: 'contact', objet, statut: mail ? 'envoye' : 'echec',
    erreur: mail ? null : erreur, par: email
  }))).then(() => {}, () => {});

  /* Le message est enregistré même si le mail a échoué. */
  return reponse({ ok: true, mail });
});
