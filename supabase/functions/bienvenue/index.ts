/* ══════════════════════════════════════════════════════════════════
   ECG Prépa — Message de bienvenue automatique
   Déploiement : nom de fonction « bienvenue », Verify JWT DÉSACTIVÉ

   Appelée par un webhook de base de données, pas par le navigateur.
   Elle part donc sur un compte qui vient d'être créé ou validé,
   sans intervention de ta part.

   Comme elle n'est pas protégée par un jeton de session, elle exige
   un mot de passe partagé dans l'en-tête « x-secret », que tu
   renseignes des deux côtés : ici en secret, et dans le webhook.

   Variables (Edge Functions → Secrets) :
     MAIL_EXPEDITEUR, MAIL_NOM, MAIL_REPONSE (facultatif)
     BREVO_API_KEY ou RESEND_API_KEY   ← déjà en place
     WEBHOOK_SECRET                    ← à créer, inventé par toi
   ══════════════════════════════════════════════════════════════════ */

import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';
import { mailBienvenue } from '../_partage/mail.ts';

const SUPABASE_URL   = Deno.env.get('SUPABASE_URL')!;
const SERVICE_KEY    = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;

const EXPEDITEUR     = Deno.env.get('MAIL_EXPEDITEUR') ?? 'contact@ecg-prepa.fr';
const NOM_EXPEDITEUR = Deno.env.get('MAIL_NOM') ?? 'ECG Prépa';
const REPONSE        = Deno.env.get('MAIL_REPONSE') ?? EXPEDITEUR;
const RESEND         = Deno.env.get('RESEND_API_KEY');
const BREVO          = Deno.env.get('BREVO_API_KEY');
const SECRET         = Deno.env.get('WEBHOOK_SECRET');

/* Modèle de secours si la table modeles_mail est vide. */
const SECOURS = {
  objet: 'Bienvenue sur ECG Prépa, {{prenom}}',
  corps:
    'Ton compte est ouvert. Tout ce qu\'il te faut pour la prépa est au même endroit : ' +
    'les cours, l\'actualité, tes langues et la culture générale.'
};

type Profil = { id?: string; email?: string; prenom?: string; nom?: string; statut?: string };

function fusionner(texte: string, u: Profil): string {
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

async function envoyerResend(a: string, objet: string, html: string, texte: string) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: `${NOM_EXPEDITEUR} <${EXPEDITEUR}>`, to: [a], reply_to: REPONSE,
      subject: objet, html, text: texte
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
      to: [{ email: a }], replyTo: { email: REPONSE },
      subject: objet, htmlContent: html, textContent: texte
    })
  });
  if (!r.ok) throw new Error(`Brevo ${r.status} : ${(await r.text()).slice(0, 300)}`);
}

const expedier = RESEND ? envoyerResend : BREVO ? envoyerBrevo : null;

/* ─── Point d'entrée ───────────────────────────────────────────── */
Deno.serve(async (req) => {
  /* Le mot de passe partagé remplace ici la session administrateur. */
  if (!SECRET || req.headers.get('x-secret') !== SECRET) {
    return new Response('non autorisé', { status: 401 });
  }
  if (!expedier) return new Response('aucun service d\'envoi', { status: 500 });

  let charge: { type?: string; record?: Profil; old_record?: Profil };
  try {
    charge = await req.json();
  } catch {
    return new Response('requête illisible', { status: 400 });
  }

  const u = charge.record ?? {};
  const avant = charge.old_record ?? {};

  /* On n'écrit qu'à un compte réellement ouvert. Si tu valides les
     inscriptions à la main, le message part au moment où tu
     autorises le compte, pas au moment de l'inscription. */
  if (u.statut !== 'actif') return new Response('compte pas encore actif', { status: 200 });
  if (charge.type === 'UPDATE' && avant.statut === 'actif') {
    return new Response('deja actif avant', { status: 200 });
  }
  if (!u.email) return new Response('pas d\'adresse', { status: 200 });

  const service = createClient(SUPABASE_URL, SERVICE_KEY, { auth: { persistSession: false } });

  /* Réglage : l'administrateur peut couper l'envoi automatique. */
  const { data: config } = await service
    .from('reglages').select('mail_bienvenue').eq('id', 1).single();
  if (config && config.mail_bienvenue === false) {
    return new Response('desactive dans les reglages', { status: 200 });
  }

  /* Garde-fou : jamais deux bienvenues à la même adresse. */
  const { data: deja } = await service
    .from('mails_envoyes').select('id')
    .eq('destinataire', u.email).eq('modele', 'bienvenue').eq('statut', 'envoye')
    .limit(1);
  if (deja && deja.length) return new Response('deja envoye', { status: 200 });

  /* Le texte vient de la table, pour que tu puisses le modifier
     sans redéployer quoi que ce soit. */
  const { data: modele } = await service
    .from('modeles_mail').select('objet, corps').eq('id', 'bienvenue').single();

  const objet = fusionner((modele?.objet || SECOURS.objet), u);
  const texte = fusionner((modele?.corps || SECOURS.corps), u);

  try {
    await expedier(u.email, objet, mailBienvenue(u.prenom || '', texte, objet), texte);
    await service.from('mails_envoyes').insert({
      destinataire: u.email, utilisateur: u.id ?? null, modele: 'bienvenue',
      objet, statut: 'envoye', par: 'automatique'
    });
    return new Response('envoye', { status: 200 });
  } catch (e) {
    const m = String((e as Error).message ?? e);
    await service.from('mails_envoyes').insert({
      destinataire: u.email, utilisateur: u.id ?? null, modele: 'bienvenue',
      objet, statut: 'echec', erreur: m.slice(0, 500), par: 'automatique'
    });
    return new Response(m, { status: 500 });
  }
});
