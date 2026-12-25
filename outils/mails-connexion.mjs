/* Écrit les deux mails de connexion envoyés par Supabase (supabase/emails/), au même habillage que les autres mails du site
   (supabase/functions/_partage/mail.ts). À recoller ensuite dans Supabase → Authentication → Emails.
   Lancer : node --experimental-strip-types outils/mails-connexion.mjs */
import { writeFileSync } from 'node:fs';
import { bloc, bouton, lettre, texte, titre, SITE } from '../supabase/functions/_partage/mail.ts';
const LIEN = '{{ .ConfirmationURL }}';
const liens = [['Aide et contact', SITE + '/contact.html'], ['Confidentialité', SITE + '/confidentialite.html']];
const mail = (fichier, objet, t, corps, b, pied) => writeFileSync(new URL('../supabase/emails/' + fichier, import.meta.url),
  lettre({ objet, etiquette: 'Mon compte', blocs: [bloc(titre(t)), bloc(texte(corps), 16), bloc(bouton(b, LIEN), 26)], pied, liens }) + '\n');
mail('confirmation-inscription.html', 'Confirme ton adresse e-mail', 'Confirme ton adresse e-mail',
  'Merci de rejoindre ECG Prépa. Un dernier clic, et ton compte est ouvert.', 'Confirmer mon adresse',
  'Tu n’as pas créé de compte ? Ignore simplement ce mail.'.replace(' ?', '\u00a0?'));
mail('mot-de-passe-oublie.html', 'Choisis un nouveau mot de passe', 'Choisis un nouveau mot de passe',
  'Clique sur le bouton, puis écris ton nouveau mot de passe. Tes cours, tes flashcards et tes favoris ne changent pas.', 'Changer mon mot de passe',
  'Tu n’as rien demandé ? Ignore ce mail, ton mot de passe reste le même.'.replace(' ?', '\u00a0?'));
