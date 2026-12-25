/* ══════════════════════════════════════════════════════════════════
   ECG Prépa — Fonction d'envoi de courriels
   Déploiement : supabase functions deploy envoyer-mail

   Cette fonction est la seule à connaître la clé du service
   d'expédition. Elle vérifie systématiquement que la personne qui
   l'appelle est bien un administrateur actif avant d'envoyer quoi
   que ce soit : la clé publique du site ne suffit pas.

   Variables à définir (Supabase → Edge Functions → Secrets) :
     MAIL_EXPEDITEUR   contact@ton-domaine.fr
     MAIL_NOM          ECG Prépa
     MAIL_REPONSE      (facultatif) adresse de réponse si différente
     RESEND_API_KEY    ─┐ l'une des deux, selon le service choisi
     BREVO_API_KEY     ─┘
   ══════════════════════════════════════════════════════════════════ */

import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';
import { mailBienvenue, mailMessage } from '../_partage/mail.ts';

const SUPABASE_URL   = Deno.env.get('SUPABASE_URL')!;
const SERVICE_KEY    = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;

const EXPEDITEUR     = Deno.env.get('MAIL_EXPEDITEUR') ?? 'contact@ecg-prepa.fr';
const NOM_EXPEDITEUR = Deno.env.get('MAIL_NOM') ?? 'ECG Prépa';
const REPONSE        = Deno.env.get('MAIL_REPONSE') ?? EXPEDITEUR;
const RESEND         = Deno.env.get('RESEND_API_KEY');
const BREVO          = Deno.env.get('BREVO_API_KEY');

const MAX_DESTINATAIRES = 200;

const entetes = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Content-Type': 'application/json'
};

function reponse(corps: unknown, code = 200) {
  return new Response(JSON.stringify(corps), { status: code, headers: entetes });
}

/* ─── Variables du message ─────────────────────────────────────── */
type Destinataire = { id?: string; email: string; prenom?: string; nom?: string };

function fusionner(texte: string, u: Destinataire): string {
  const valeurs: Record<string, string> = {
    prenom: u.prenom || u.nom || 'à toi',
    nom: u.nom || '',
    email: u.email || '',
    site: NOM_EXPEDITEUR,
    date: new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })
  };
  return String(texte || '').replace(/\{\{\s*([a-z]+)\s*\}\}/gi, (tout, cle) => {
    const v = valeurs[String(cle).toLowerCase()];
    return v === undefined ? tout : v;
  });
}

/* ─── Les deux services d'expédition ───────────────────────────── */
async function envoyerResend(a: string, objet: string, html: string, texte: string) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: `${NOM_EXPEDITEUR} <${EXPEDITEUR}>`,
      to: [a],
      reply_to: REPONSE,
      subject: objet,
      html,
      text: texte
    })
  });
  if (!r.ok) throw new Error(`Resend ${r.status} : ${(await r.text()).slice(0, 300)}`);
}

async function envoyerBrevo(a: string, objet: string, html: string, texte: string) {
  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': BREVO!, 'Content-Type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({
      sender: { email: EXPEDITEUR, name: NOM_EXPEDITEUR },
      to: [{ email: a }],
      replyTo: { email: REPONSE },
      subject: objet,
      htmlContent: html,
      textContent: texte
    })
  });
  if (!r.ok) throw new Error(`Brevo ${r.status} : ${(await r.text()).slice(0, 300)}`);
}

const expedier = RESEND ? envoyerResend : BREVO ? envoyerBrevo : null;

/* ─── Point d'entrée ───────────────────────────────────────────── */
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: entetes });
  if (req.method !== 'POST') return reponse({ erreur: 'Méthode non autorisée.' }, 405);

  if (!expedier) {
    return reponse({ erreur: 'Aucun service d\'envoi configuré : ajoute RESEND_API_KEY ou BREVO_API_KEY.' }, 500);
  }

  /* 1. Qui appelle ? ------------------------------------------------ */
  const entete = req.headers.get('Authorization') ?? '';
  if (!entete.startsWith('Bearer ')) return reponse({ erreur: 'Connexion requise.' }, 401);

  const service = createClient(SUPABASE_URL, SERVICE_KEY, { auth: { persistSession: false } });
  const { data: auth, error: errAuth } = await service.auth.getUser(entete.slice(7));
  if (errAuth || !auth?.user) return reponse({ erreur: 'Session invalide.' }, 401);

  /* 2. Est-ce bien un administrateur actif ? ------------------------ */
  const { data: profil } = await service
    .from('profils')
    .select('role, statut, email')
    .eq('id', auth.user.id)
    .single();

  if (!profil || profil.role !== 'admin' || profil.statut !== 'actif') {
    return reponse({ erreur: 'Action réservée aux administrateurs.' }, 403);
  }

  /* 3. Le message ---------------------------------------------------- */
  let charge: {
    destinataires?: Destinataire[];
    objet?: string;
    corps?: string;
    modele?: string;
  };
  try {
    charge = await req.json();
  } catch {
    return reponse({ erreur: 'Requête illisible.' }, 400);
  }

  const liste = (charge.destinataires ?? []).filter(
    (u) => u && typeof u.email === 'string' && /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(u.email)
  );
  const objet = String(charge.objet ?? '').trim();
  const corps = String(charge.corps ?? '').trim();

  if (!liste.length) return reponse({ erreur: 'Aucun destinataire valide.' }, 400);
  if (liste.length > MAX_DESTINATAIRES)
    return reponse({ erreur: `Maximum ${MAX_DESTINATAIRES} destinataires par envoi.` }, 400);
  if (!objet) return reponse({ erreur: 'L\'objet est vide.' }, 400);
  if (!corps) return reponse({ erreur: 'Le message est vide.' }, 400);

  /* 4. Envoi, par petits paquets pour rester sous les limites ------- */
  const echecs: { email: string; erreur: string }[] = [];
  const journal: Record<string, unknown>[] = [];
  let envoyes = 0;

  const PAQUET = 5;
  for (let i = 0; i < liste.length; i += PAQUET) {
    await Promise.all(
      liste.slice(i, i + PAQUET).map(async (u) => {
        const o = fusionner(objet, u);
        const texte = fusionner(corps, u);
        try {
          await expedier(u.email, o, charge.modele === 'bienvenue' ? mailBienvenue(u.prenom || '', texte, o) : mailMessage(o, texte, charge.modele), texte);
          envoyes++;
          journal.push({
            destinataire: u.email, utilisateur: u.id ?? null,
            modele: charge.modele ?? 'libre', objet: o,
            statut: 'envoye', par: profil.email
          });
        } catch (e) {
          const m = String((e as Error).message ?? e);
          echecs.push({ email: u.email, erreur: m });
          journal.push({
            destinataire: u.email, utilisateur: u.id ?? null,
            modele: charge.modele ?? 'libre', objet: o,
            statut: 'echec', erreur: m.slice(0, 500), par: profil.email
          });
        }
      })
    );
    if (i + PAQUET < liste.length) await new Promise((r) => setTimeout(r, 600));
  }

  /* 5. Trace ---------------------------------------------------------- */
  if (journal.length) {
    await service.from('mails_envoyes').insert(journal).then(() => {}, () => {});
  }

  return reponse({ envoyes, echecs });
});
