/* Thème du jour d'anglais, 24 décembre 2026 (voir CLAUDE.md, « Thème du jour »).
   Phrases du propriétaire, tirées de franceinfo, « La diplomate guyanienne Catherine Pollard nommée secrétaire générale
   de l'ONU par intérim » (23 décembre 2026) :
   https://www.franceinfo.fr/monde/onu/la-diplomate-guyanienne-catherine-pollard-nommee-secretaire-generale-de-l-onu-par-interim_8342042.html
   ((…)) = mot d'une carte du paquet d'anglais (cartes, dans l'ordre) ; [[…]] = mot nouveau (aides, dans l'ordre).
   Motifs `ok` et `re` : expressions régulières en minuscules, sans accents, nombres en chiffres, orthographe
   américaine, jamais de tiret (flashcards/theme-correcteur.js). */
window.ECG_THEMES_DONNEES = window.ECG_THEMES_DONNEES || {};
window.ECG_THEMES_DONNEES["anglais/2026-12-24"] = {
  "langue": "anglais",
  "date": "2026-12-24",
  "titre": "Catherine Pollard nommée à la tête de l'ONU par intérim",
  "source": {
    "media": "franceinfo",
    "titre": "La diplomate guyanienne Catherine Pollard nommée secrétaire générale de l'ONU par intérim",
    "date": "23 décembre 2026",
    "url": "https://www.franceinfo.fr/monde/onu/la-diplomate-guyanienne-catherine-pollard-nommee-secretaire-generale-de-l-onu-par-interim_8342042.html"
  },
  "phrases": [
    {
      "fr": "Une solution provisoire. La diplomate [[guyanienne]] Catherine Pollard a été officiellement nommée secrétaire générale de l’ONU [[par intérim]] du 1er janvier au 28 février et a [[prêté serment]] le 23 décembre.",
      "cartes": [],
      "aides": [
        {
          "fr": "guyanien, guyanienne (du Guyana)",
          "en": "Guyanese"
        },
        {
          "fr": "par intérim (pour un temps, en attendant)",
          "en": "interim, acting"
        },
        {
          "fr": "prêter serment (entrer en fonction)",
          "en": "to be sworn in"
        }
      ],
      "proposition": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23.",
      "autres": [
        "A temporary solution. Catherine Pollard, a diplomat from Guyana, has been officially named acting Secretary-General of the United Nations from 1 January to 28 February, and she took the oath of office on 23 December."
      ],
      "tests": [
        "A provisional solution: the Guyanese diplomat Catherine Pollard has officially been appointed interim Secretary-General of the UN from January 1st to February 28th and was sworn in on December 23rd.",
        "A short-term fix. Catherine Pollard, a Guyanese diplomat, was officially named UN Secretary-General ad interim from the first of January to the twenty-eighth of February, and took the oath on December 23."
      ],
      "morceaux": [
        {
          "fr": "Une solution provisoire.",
          "en": "A stopgap solution.",
          "pts": 0.5,
          "pourquoi": "Provisoire, qui ne doit pas durer : temporary, provisional, interim ou stopgap (une solution « bouche-trou »). L'adjectif se place devant le nom : a temporary solution.",
          "ok": [
            "(a |an )?(temporary|provisional|interim|stopgap|stop gap|makeshift|short term|transitional) (solution|fix|arrangement|measure|answer)"
          ],
          "fautes": [
            {
              "re": [
                "(solution|fix|arrangement|measure) (temporary|provisional|provisory|interim|transitional)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a solution temporary",
              "juste": "a temporary solution",
              "pourquoi": "En anglais, l'adjectif épithète se place devant le nom qu'il qualifie, jamais derrière comme souvent en français. A solution temporary sonne comme une faute de débutant.",
              "regle": "Adjectif + nom : <b>a temporary solution</b>.",
              "ex": "The UN found a temporary solution.",
              "exfr": "L'ONU a trouvé une solution provisoire.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "une solution provisoire",
                "en": "a temporary solution"
              },
              "test": "A solution temporary. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "provisory"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "a provisory solution",
              "juste": "a provisional solution",
              "pourquoi": "Provisory est un calque de « provisoire » : le mot est vieilli et presque inconnu des anglophones. On dit provisional, temporary, ou stopgap pour une solution d'attente.",
              "regle": "Provisoire : <b>temporary</b>, <b>provisional</b>, <b>stopgap</b>.",
              "ex": "It is only a stopgap measure.",
              "exfr": "Ce n'est qu'une mesure provisoire.",
              "carte": {
                "fr": "provisoire",
                "en": "temporary, provisional"
              },
              "test": "A provisory solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            }
          ]
        },
        {
          "fr": "La diplomate guyanienne Catherine Pollard",
          "en": "Guyanese diplomat Catherine Pollard",
          "pts": 0.5,
          "pourquoi": "Guyanien, du Guyana : Guyanese, avec une majuscule comme tout adjectif de nationalité. Devant un nom de personne, le titre s'emploie souvent sans article (Guyanese diplomat Catherine Pollard) ; on peut aussi écrire Catherine Pollard, a Guyanese diplomat.",
          "ok": [
            "(the |a )?guyanese (diplomat|career diplomat) (catherine )?pollard",
            "(catherine )?pollard (a|the) (guyanese (diplomat|career diplomat)|diplomat from guyana)"
          ],
          "fautes": [
            {
              "re": [
                "guyanian",
                "guyanan",
                "guyanais",
                "guyanaise",
                "guyanienne",
                "guyanien",
                "guyaneese",
                "guianian"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Guyanian diplomat",
              "juste": "Guyanese diplomat",
              "pourquoi": "L'adjectif de nationalité ne se fabrique pas sur le modèle du français : Guyana donne Guyanese, comme China donne Chinese ou Portugal Portuguese. Guyanian n'existe pas.",
              "regle": "Du Guyana : <b>Guyanese</b> (comme Chinese, Portuguese).",
              "ex": "The Guyanese government welcomed the news.",
              "exfr": "Le gouvernement guyanien a salué la nouvelle.",
              "carte": {
                "fr": "guyanien",
                "en": "Guyanese"
              },
              "test": "A stopgap solution. Guyanian diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "diplomat guyanese"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the diplomat Guyanese",
              "juste": "the Guyanese diplomat",
              "pourquoi": "L'adjectif de nationalité est un adjectif comme les autres : il se place devant le nom. The diplomat Guyanese suit l'ordre du français et ne se dit pas.",
              "regle": "Adjectif devant le nom : <b>a Guyanese diplomat</b>.",
              "ex": "A French diplomat chaired the meeting.",
              "exfr": "Un diplomate français a présidé la réunion.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "la diplomate guyanienne",
                "en": "the Guyanese diplomat"
              },
              "test": "A stopgap solution. The diplomat Guyanese Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            }
          ]
        },
        {
          "fr": "a été officiellement nommée",
          "en": "was officially appointed",
          "pts": 1,
          "pourquoi": "Nommer à un poste : to appoint (ou to name). Le passif se forme avec be + participe passé : was appointed. Avec une date (du 1er janvier…), le prétérit convient ; le present perfect (has been appointed) annonce une nouvelle et reste juste ici.",
          "ok": [
            "(was|has been|had been|has now been|was now) (officially |formally )?(appointed|named|designated|chosen|selected|installed|confirmed)( officially| formally)?",
            "(has|was) (officially|formally) been (appointed|named|designated|chosen|selected)"
          ],
          "fautes": [
            {
              "re": [
                "(was|has been|is|had been) (officially |formally )?(nominated)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "was nominated",
              "juste": "was appointed",
              "pourquoi": "To nominate veut dire « proposer comme candidat » : un nominee attend encore d'être choisi ou confirmé. Pollard a été nommée pour de bon, ce que dit to appoint (ou to name).",
              "regle": "Nommer à un poste : <b>to appoint</b>. To nominate : proposer un candidat.",
              "ex": "The president nominated a judge, and the Senate confirmed her.",
              "exfr": "Le président a proposé une juge, et le Sénat l'a confirmée.",
              "carte": {
                "fr": "nommer (à un poste)",
                "en": "to appoint (to nominate = proposer)"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially nominated interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "(was|has been|is|had been) (officially |formally )?(appoint|name|designate|nominate|choose)",
                "(has|have) (officially |formally )?(appoint|appointed|named|name) (as )?(interim|acting|the|un)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has been appoint",
              "juste": "has been appointed",
              "pourquoi": "Le passif se forme avec be suivi du participe passé : has been appointed, was named. Sans le -ed (ou sans be), la phrase ne dit plus que Pollard a été nommée.",
              "regle": "Passif : <b>be + participe passé</b> (was appointed).",
              "ex": "She was appointed last week.",
              "exfr": "Elle a été nommée la semaine dernière.",
              "lecon": {
                "n": 25,
                "ancre": "formation",
                "titre": "La formation du passif"
              },
              "carte": {
                "fr": "a été nommée",
                "en": "was appointed (be + participe passé)"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard has been officially appoint interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "(is|are) (officially |formally )?(appointed|named|designated)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "is officially appointed",
              "juste": "was officially appointed",
              "pourquoi": "« A été nommée » est un passé composé : la nomination a déjà eu lieu. Is appointed, au présent, en fait une habitude ou un fait en cours. Il faut was appointed (ou has been appointed).",
              "regle": "A été nommé : <b>was appointed</b> ou <b>has been appointed</b>.",
              "ex": "He was appointed in 2017.",
              "exfr": "Il a été nommé en 2017.",
              "lecon": {
                "n": 25,
                "ancre": "formation",
                "titre": "La formation du passif"
              },
              "carte": {
                "fr": "a été nommée",
                "en": "was appointed"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard is officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn in on December 23."
            }
          ]
        },
        {
          "fr": "secrétaire générale de l’ONU par intérim",
          "en": "interim UN Secretary-General",
          "pts": 1,
          "pourquoi": "Secrétaire général de l'ONU : UN Secretary-General (ou Secretary-General of the United Nations), le titre officiel, avec le mot general derrière. Par intérim : interim ou acting, placé devant le titre (interim Secretary-General), ou ad interim derrière.",
          "ok": [
            "(as )?(the |an )?(interim|acting|temporary|caretaker|stopgap|transitional) (un |united nations |u n )?secretary general( of the (un|united nations|u n|organization))?",
            "(as )?(the )?(un |united nations )?secretary general( of the (un|united nations))? (ad interim|on an interim basis|in an interim capacity|in an acting capacity|for an interim period)"
          ],
          "fautes": [
            {
              "re": [
                "(by|per|par|in|for) (interim|the interim|interim basis)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "Secretary-General by interim",
              "juste": "interim Secretary-General",
              "pourquoi": "« Par intérim » ne se traduit pas mot à mot : by interim ou per interim n'existent pas. L'anglais emploie interim ou acting comme un adjectif, devant le titre : the interim president, the acting director.",
              "regle": "Par intérim : <b>interim</b>, <b>acting</b> (devant le titre).",
              "ex": "She is the acting head of the agency.",
              "exfr": "Elle dirige l'agence par intérim.",
              "carte": {
                "fr": "par intérim",
                "en": "interim, acting (devant le titre)"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed UN Secretary-General by interim from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "general secretary",
                "secretary generale",
                "secretary general woman",
                "secretary generals of"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "General Secretary of the UN",
              "juste": "UN Secretary-General",
              "pourquoi": "À l'ONU, le titre officiel est Secretary-General, avec general derrière et invariable, même pour une femme. General Secretary est le titre du chef d'un parti ou d'un syndicat (the General Secretary of the TUC).",
              "regle": "Secrétaire général de l'ONU : <b>the UN Secretary-General</b>.",
              "ex": "The Secretary-General addressed the Assembly.",
              "exfr": "Le secrétaire général s'est adressé à l'Assemblée.",
              "carte": {
                "fr": "le secrétaire général de l'ONU",
                "en": "the UN Secretary-General"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN General Secretary from January 1 to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "(the )?onu",
                "organization of (the )?united nations"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Secretary-General of the ONU",
              "juste": "Secretary-General of the UN",
              "pourquoi": "ONU est le sigle français (Organisation des Nations unies). En anglais, l'organisation s'appelle the United Nations, ou the UN, sans le mot organization.",
              "regle": "L'ONU : <b>the UN</b>, <b>the United Nations</b>.",
              "ex": "The UN was founded in 1945.",
              "exfr": "L'ONU a été fondée en 1945.",
              "carte": {
                "fr": "l'ONU",
                "en": "the UN, the United Nations"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim Secretary-General of the ONU from January 1 to February 28 and was sworn in on December 23."
            }
          ]
        },
        {
          "fr": "du 1er janvier au 28 février",
          "en": "from January 1 to February 28",
          "pts": 0.5,
          "pourquoi": "Du… au… : from… to… (ou until, through en américain). La date s'écrit January 1 ou 1 January ; « 1er » devient 1st, ou s'écrit sans rien.",
          "ok": [
            "(from|between) (january (the )?(1(st)?|first)|(the )?(1(st)?|first) (of )?january) (to|until|till|through|thru|and) (february (the )?(28(th)?|20 eighth)|(the )?(28(th)?|20 eighth) (of )?february)",
            "(for the period )?(from|between) (january (the )?(1(st)?|first)|(the )?(1(st)?|first) (of )?january) (to|until|till|through|and) (the end of february|(february (the )?(28(th)?|20 eighth)|(the )?(28(th)?|20 eighth) (of )?february))"
          ],
          "fautes": [
            {
              "re": [
                "1er"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "January 1er",
              "juste": "January 1 (1st)",
              "pourquoi": "1er est l'abréviation française de « premier ». En anglais, l'ordinal s'abrège 1st (first), ou disparaît : January 1, 1 January.",
              "regle": "Le 1er janvier : <b>January 1</b>, <b>January 1st</b>, <b>1 January</b>.",
              "ex": "The new law takes effect on January 1.",
              "exfr": "La nouvelle loi entre en vigueur le 1er janvier.",
              "lecon": {
                "n": 11,
                "ancre": "dates",
                "titre": "Les dates"
              },
              "carte": {
                "fr": "le 1er janvier",
                "en": "January 1 (1st)"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1er to February 28 and was sworn in on December 23."
            },
            {
              "re": [
                "since (january (the )?(1(st)?|first)|(the )?(1(st)?|first) (of )?january)",
                "of (january (the )?(1(st)?|first)|(the )?(1(st)?|first) (of )?january) (to|at|until) (february (the )?(28(th)?|20 eighth)|(the )?(28(th)?|20 eighth) (of )?february)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "since January 1",
              "juste": "from January 1",
              "pourquoi": "« Du… au… » donne les deux bornes d'une période : from… to…. Since veut dire « depuis » et suppose que la situation a déjà commencé et dure encore, ce qui n'est pas le cas : le mandat commence le 1er janvier.",
              "regle": "Du… au… : <b>from… to…</b> (since = depuis).",
              "ex": "The talks will run from Monday to Friday.",
              "exfr": "Les discussions dureront du lundi au vendredi.",
              "carte": {
                "fr": "du… au…",
                "en": "from… to…"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General since January 1 to February 28 and was sworn in on December 23."
            }
          ]
        },
        {
          "fr": "et a prêté serment le 23 décembre.",
          "en": "and was sworn in on December 23",
          "pts": 0.5,
          "pourquoi": "Prêter serment en entrant en fonction : to be sworn in (passif, avec la particule in), ou to take the oath (of office). Devant une date, la préposition on : on December 23. Avec une date passée, le prétérit s'impose.",
          "ok": [
            "(and )?(she )?(was|got) sworn in(to office)?( on| the)? (december (the )?(23(rd)?|20 third)|(the )?(23(rd)?|20 third) (of )?december|wednesday( december (the )?23(rd)?| (the )?23(rd)? (of )?december)?)",
            "(and )?(she )?(took|swore) (the|an|her) oath( of office)?( on| the)? (december (the )?(23(rd)?|20 third)|(the )?(23(rd)?|20 third) (of )?december|wednesday( december (the )?23(rd)?| (the )?23(rd)? (of )?december)?)",
            "(and )?(she )?(was|got) sworn in(to office)?( 2 days later)?",
            "(and )?(she )?(was|got) sworn in(to office)? (on )?(december (the )?(23(rd)?|20 third)|(the )?(23(rd)?|20 third) (of )?december|wednesday( december (the )?23(rd)?| (the )?23(rd)? (of )?december)?)"
          ],
          "fautes": [
            {
              "re": [
                "(lent|lend|lended|loaned|gave|borrowed|lending) (an |the |her |a )?(oath|serment|sermon|swear)"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "lent an oath",
              "juste": "was sworn in",
              "pourquoi": "« Prêter serment » ne se traduit pas mot à mot : to lend veut dire prêter de l'argent ou un objet. L'anglais dit to take an oath, ou, pour une prise de fonction, to be sworn in.",
              "regle": "Prêter serment : <b>to take an oath</b>, <b>to be sworn in</b>.",
              "ex": "The new president was sworn in on Monday.",
              "exfr": "Le nouveau président a prêté serment lundi.",
              "carte": {
                "fr": "prêter serment",
                "en": "to be sworn in, to take an oath"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and lent an oath on December 23."
            },
            {
              "re": [
                "(has|have) (been sworn in|sworn in|taken (the |an |her )?oath)( of office)? (on|the) (december (the )?(23(rd)?|20 third)|(the )?(23(rd)?|20 third) (of )?december|wednesday( december (the )?23(rd)?| (the )?23(rd)? (of )?december)?)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has been sworn in on December 23",
              "juste": "was sworn in on December 23",
              "pourquoi": "Une date passée précise (on December 23) situe l'action dans un passé coupé du présent : le prétérit est obligatoire. Le present perfect ne s'emploie jamais avec une date.",
              "regle": "Date passée : <b>prétérit</b> (was sworn in on December 23).",
              "ex": "She took office on January 1, 2017.",
              "exfr": "Elle a pris ses fonctions le 1er janvier 2017.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "a prêté serment le 23 décembre",
                "en": "was sworn in on December 23 (prétérit)"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and has been sworn in on December 23."
            },
            {
              "re": [
                "(was|has been|got) sworn( on| the)? (december (the )?(23(rd)?|20 third)|(the )?(23(rd)?|20 third) (of )?december|wednesday( december (the )?23(rd)?| (the )?23(rd)? (of )?december)?)"
              ],
              "type": "oubli",
              "pts": 0.25,
              "faux": "was sworn on December 23",
              "juste": "was sworn in on December 23",
              "pourquoi": "To swear in est un verbe à particule : c'est in qui donne le sens de « faire entrer en fonction ». Sans in, she was sworn ne dit rien de clair (to swear : jurer, dire des jurons).",
              "regle": "Prêter serment : <b>to be sworn in</b> (avec in).",
              "ex": "The ministers will be sworn in tomorrow.",
              "exfr": "Les ministres prêteront serment demain.",
              "carte": {
                "fr": "être investi, prêter serment",
                "en": "to be sworn in"
              },
              "test": "A stopgap solution. Guyanese diplomat Catherine Pollard was officially appointed interim UN Secretary-General from January 1 to February 28 and was sworn on December 23."
            }
          ]
        }
      ]
    },
    {
      "fr": "L'Assemblée générale a ((confirmé)) le choix par le Conseil de sécurité, ne parvenant pas à désigner un nouveau secrétaire général permanent, de cette [[haute responsable]] chargée de gérer l'organisation.",
      "cartes": [
        {
          "id": "549e320c98",
          "fr": "confirmer, approuver (une nomination)",
          "en": "to confirm",
          "re": "(confirm|confirmed|confirms|confirming)"
        }
      ],
      "aides": [
        {
          "fr": "un, une haut(e) responsable (de l'ONU)",
          "en": "a senior official"
        }
      ],
      "proposition": "The General Assembly confirmed the Security Council's choice of this senior official in charge of managing the organization, as the Council had failed to appoint a new permanent Secretary-General.",
      "autres": [
        "The General Assembly has confirmed the choice made by the Security Council, which was unable to designate a new permanent Secretary-General, of this high-ranking official responsible for running the organization."
      ],
      "tests": [
        "The General Assembly endorsed the Security Council's selection of this top official tasked with managing the institution, the Council having failed to name a new permanent Secretary-General.",
        "Unable to appoint a new permanent Secretary-General, the Security Council chose this senior official in charge of running the organisation, and the General Assembly confirmed the choice of the Security Council."
      ],
      "morceaux": [
        {
          "fr": "L'Assemblée générale a confirmé",
          "en": "The General Assembly confirmed",
          "pts": 1,
          "pourquoi": "L'Assemblée générale : the General Assembly, avec l'adjectif devant le nom. Confirmer une nomination : to confirm (ou to approve, to endorse). Le fait est daté par le contexte : prétérit (confirmed), ou present perfect pour une nouvelle (has confirmed).",
          "ok": [
            "(the )?(un |united nations )?general assembly (has |had |then |also |formally |officially |subsequently )?(confirmed|approved|endorsed|ratified|upheld|validated|rubber stamped)",
            "(the )?(un |united nations )?general assembly (has |had )?(formally |officially |then )?(confirmed|approved|endorsed|ratified|validated)"
          ],
          "fautes": [
            {
              "re": [
                "assembly general",
                "general's assembly",
                "assembly generale"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the Assembly General",
              "juste": "the General Assembly",
              "pourquoi": "En anglais, l'adjectif se place devant le nom, même dans un nom d'institution : the General Assembly, the Security Council. The Assembly General garde l'ordre du français.",
              "regle": "L'Assemblée générale : <b>the General Assembly</b>.",
              "ex": "The General Assembly meets every September.",
              "exfr": "L'Assemblée générale se réunit chaque mois de septembre.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "l'Assemblée générale (de l'ONU)",
                "en": "the General Assembly"
              },
              "test": "The Assembly General confirmed the Security Council's choice of this senior official in charge of managing the organization, as the Council had failed to appoint a new permanent Secretary-General."
            },
            {
              "re": [
                "(has|have) (confirm|approve|endorse)",
                "general assembly confirm (the|this)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "has confirm",
              "juste": "has confirmed",
              "pourquoi": "Le present perfect se forme avec have suivi du participe passé : has confirmed. Has confirm mélange deux temps ; et sans terminaison, confirm est un présent, pas un passé.",
              "regle": "Present perfect : <b>has + participe passé</b> (has confirmed).",
              "ex": "The Assembly has approved the budget.",
              "exfr": "L'Assemblée a approuvé le budget.",
              "lecon": {
                "n": 14,
                "ancre": "formation",
                "titre": "La formation du present perfect"
              },
              "carte": {
                "fr": "a confirmé",
                "en": "has confirmed, confirmed"
              },
              "test": "The General Assembly has confirm the Security Council's choice of this senior official in charge of managing the organization, as the Council had failed to appoint a new permanent Secretary-General."
            }
          ]
        },
        {
          "fr": "le choix par le Conseil de sécurité",
          "en": "the Security Council's choice",
          "pts": 0.5,
          "pourquoi": "Le Conseil de sécurité : the Security Council (security devant council). Le choix par le Conseil : the Security Council's choice (génitif), ou the choice made by the Security Council.",
          "ok": [
            "(the )?security council's (choice|selection|decision|pick|nomination|recommendation)",
            "the (choice|selection|pick|nomination|recommendation|decision) (made |taken )?(by|of) the (security council|council)",
            "the (security council|council) (chose|had chosen|selected|had selected|picked|had picked|recommended|had recommended)"
          ],
          "fautes": [
            {
              "re": [
                "council of security('s)?",
                "security's council",
                "securities council",
                "council security"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the Council of Security",
              "juste": "the Security Council",
              "pourquoi": "Le nom de l'organe se calque mal : en anglais, le nom qui précise se met devant comme un adjectif, the Security Council. The Council of Security n'est pas le nom de l'institution.",
              "regle": "Le Conseil de sécurité : <b>the Security Council</b>.",
              "ex": "Russia holds a permanent seat on the Security Council.",
              "exfr": "La Russie a un siège permanent au Conseil de sécurité.",
              "carte": {
                "fr": "le Conseil de sécurité",
                "en": "the Security Council"
              },
              "test": "The General Assembly confirmed the Council of Security's choice of this senior official in charge of managing the organization, as the Council had failed to appoint a new permanent Secretary-General."
            }
          ]
        },
        {
          "fr": "de cette haute responsable",
          "en": "of this senior official",
          "pts": 0.5,
          "pourquoi": "Un haut responsable d'une organisation : a senior official (ou a high-ranking official, a top official). Responsible est un adjectif (responsable de) : il ne désigne jamais une personne.",
          "ok": [
            "(of )?(this|the|a) (senior|high ranking|top|high level|high|leading|top level) (un |united nations )?(official|officer|executive|administrator|civil servant|figure|manager)",
            "(this|the) (senior|top) (un )?(official|figure)"
          ],
          "fautes": [
            {
              "re": [
                "(high|haute|haut|top|senior|great|big) (responsible|responsibles|responsable)",
                "(this|the|a) responsible"
              ],
              "type": "barbarisme",
              "pts": 0.5,
              "faux": "this high responsible",
              "juste": "this senior official",
              "pourquoi": "Responsible est un adjectif (responsible for : chargé de) : il ne peut pas désigner une personne. Un haut responsable se dit a senior official, a high-ranking official ou a top official.",
              "regle": "Un haut responsable : <b>a senior official</b>.",
              "ex": "A senior UN official confirmed the figures.",
              "exfr": "Un haut responsable de l'ONU a confirmé les chiffres.",
              "carte": {
                "fr": "un haut responsable",
                "en": "a senior official"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this high responsible in charge of managing the organization, as the Council had failed to appoint a new permanent Secretary-General."
            }
          ]
        },
        {
          "fr": "ne parvenant pas à désigner",
          "en": "as the Council had failed to appoint",
          "pts": 0.5,
          "pourquoi": "Ne pas parvenir à faire : to fail to do, ou to be unable to do. On peut garder la participiale (having failed to, unable to) ou expliquer la cause (as the Council had failed to). Désigner quelqu'un à un poste : to appoint, to name, to designate.",
          "ok": [
            "(having failed|failing|unable|being unable|having been unable|not being able|not able|after failing|(it|the council|the security council|which|the latter|they) (had |has )?failed|(it|the council|the security council|which|the latter) (was|had been|has been) unable|(it|the council|the security council|which|the latter) (could not|did not manage|had not managed|has not managed|was not able|had not been able)) (to )?(appoint|designate|name|choose|select|pick|elect|agree on)",
            "(it|the council|the security council|which) (could not|was unable to|failed to) (agree on|settle on|decide on)"
          ],
          "fautes": [
            {
              "re": [
                "(arriving|arrive|arrived|arrives) to (appoint|designate|name|choose|select)",
                "(reaching|reach|reached|parvening|parvene) to (appoint|designate|name|choose|select)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "not arriving to appoint",
              "juste": "failing to appoint",
              "pourquoi": "« Parvenir à » ne se traduit ni par to arrive (arriver quelque part) ni par to reach (atteindre un lieu, un chiffre). Pour un échec, l'anglais dit to fail to do, to be unable to do, ou not to manage to do.",
              "regle": "Ne pas parvenir à : <b>to fail to</b>, <b>to be unable to</b>.",
              "ex": "The Council failed to agree on a candidate.",
              "exfr": "Le Conseil n'est pas parvenu à s'entendre sur un candidat.",
              "carte": {
                "fr": "ne pas parvenir à faire",
                "en": "to fail to do, to be unable to do"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this senior official in charge of managing the organization, as the Council had not arrived to appoint a new permanent Secretary-General."
            },
            {
              "re": [
                "(succeeding|succeed|succeeded|succeeds) to (appoint|designate|name|choose|select|agree)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "not succeeding to appoint",
              "juste": "not succeeding in appointing",
              "pourquoi": "To succeed se construit avec in suivi de la forme en -ing : to succeed in appointing. Après une préposition, le verbe est toujours en -ing. Le plus simple reste to fail to appoint.",
              "regle": "Réussir à : <b>to succeed in + V-ing</b> (ou to manage to + verbe).",
              "ex": "They succeeded in reaching a deal.",
              "exfr": "Ils ont réussi à conclure un accord.",
              "lecon": {
                "n": 23,
                "ancre": "prepositions",
                "titre": "Préposition + V-ing"
              },
              "carte": {
                "fr": "réussir à faire",
                "en": "to succeed in doing"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this senior official in charge of managing the organization, as the Council had not succeeded to appoint a new permanent Secretary-General."
            }
          ]
        },
        {
          "fr": "un nouveau secrétaire général permanent",
          "en": "a new permanent Secretary-General",
          "pts": 0.5,
          "pourquoi": "Un nouveau secrétaire général permanent : a new permanent Secretary-General. Les deux adjectifs se placent devant le titre : new, puis permanent. Secretary-General reste le titre officiel de l'ONU.",
          "ok": [
            "(a |the )?(new )?permanent (un |united nations )?secretary general",
            "(a |the )?new (un |united nations )?secretary general (on a permanent basis|permanently|for a full term)",
            "(a |the )?(new )?(full time|full term) (un )?secretary general",
            "(a |the )?(new )?permanent (successor|head|leader)"
          ],
          "fautes": [
            {
              "re": [
                "secretary general permanent",
                "secretary generals? permanents?"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a new Secretary-General permanent",
              "juste": "a new permanent Secretary-General",
              "pourquoi": "Permanent est un adjectif : il se place devant le nom qu'il qualifie, avec new. A new Secretary-General permanent suit l'ordre du français.",
              "regle": "Adjectifs devant le nom : <b>a new permanent Secretary-General</b>.",
              "ex": "The UN needs a permanent leader.",
              "exfr": "L'ONU a besoin d'un dirigeant permanent.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "un nouveau secrétaire général permanent",
                "en": "a new permanent Secretary-General"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this senior official in charge of managing the organization, as the Council had failed to appoint a new Secretary-General permanent."
            }
          ]
        },
        {
          "fr": "chargée de gérer l'organisation.",
          "en": "in charge of managing the organization",
          "pts": 1,
          "pourquoi": "Chargé de : in charge of (ou responsible for, tasked with), suivi de la forme en -ing, puisque of et for sont des prépositions : in charge of managing. Gérer une organisation : to manage, to run.",
          "ok": [
            "(who is |who was |who has been |already )?(in charge of|responsible for|tasked with|charged with) (managing|running|administering|overseeing|handling|the management of|the running of|the day to day running of) (the )?(organization|institution|un|united nations|body|un's management)",
            "whose (job|role|task|mission) (is|was) to (manage|run|administer|oversee) the (organization|institution|un|united nations)",
            "(in charge of|responsible for) (management|managing|the management) (at|of) the (organization|un|united nations)"
          ],
          "fautes": [
            {
              "re": [
                "(in charge|responsible|charged|tasked) (to|of|for|with) (manage|run|administer|oversee|handle)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "in charge of manage",
              "juste": "in charge of managing",
              "pourquoi": "Of, for et with sont des prépositions : le verbe qui les suit prend toujours la forme en -ing (in charge of managing, responsible for running). In charge to manage ou of manage n'existent pas.",
              "regle": "Préposition + <b>V-ing</b> : in charge of managing.",
              "ex": "She is responsible for running the budget.",
              "exfr": "Elle est chargée de gérer le budget.",
              "lecon": {
                "n": 23,
                "ancre": "prepositions",
                "titre": "Préposition + V-ing"
              },
              "carte": {
                "fr": "chargé de gérer",
                "en": "in charge of managing"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this senior official in charge of manage the organization, as the Council had failed to appoint a new permanent Secretary-General."
            },
            {
              "re": [
                "charged of",
                "loaded (of|with) (managing|running)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "charged of managing",
              "juste": "in charge of managing",
              "pourquoi": "« Chargé de » se calque mal : charged of n'existe pas (to be charged with veut aussi dire « être inculpé de »). Pour une mission, l'anglais dit in charge of ou responsible for.",
              "regle": "Chargé de : <b>in charge of</b>, <b>responsible for</b>.",
              "ex": "He is in charge of the investigation.",
              "exfr": "Il est chargé de l'enquête.",
              "carte": {
                "fr": "chargé de (une mission)",
                "en": "in charge of, responsible for"
              },
              "test": "The General Assembly confirmed the Security Council's choice of this senior official charged of managing the organization, as the Council had failed to appoint a new permanent Secretary-General."
            }
          ]
        }
      ]
    },
    {
      "fr": "Engagé depuis juillet dans un processus de sélection complexe pour succéder au Portugais Antonio Guterres, dont le [[mandat]] s'achève le 31 décembre, le Conseil semble être [[dans l'impasse]].",
      "cartes": [],
      "aides": [
        {
          "fr": "le mandat (durée d'une fonction)",
          "en": "the term (of office)"
        },
        {
          "fr": "dans l'impasse (bloqué, sans accord)",
          "en": "deadlocked, at an impasse"
        }
      ],
      "proposition": "Engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked.",
      "autres": [
        "Having been involved since July in a complicated selection process to replace the Portuguese Antonio Guterres, whose mandate expires on 31 December, the Council appears to be at an impasse."
      ],
      "tests": [
        "The Council, which has been engaged since July in a complex selection process to succeed Portuguese diplomat Antonio Guterres, whose term ends on December 31st, seems to be at a standstill.",
        "Since July, the Council has been caught up in a complex selection process to find a successor to Antonio Guterres of Portugal, whose term of office comes to an end on December 31, and it seems to be stuck."
      ],
      "morceaux": [
        {
          "fr": "Engagé… dans",
          "en": "Engaged in",
          "pts": 0.5,
          "pourquoi": "Engagé dans un processus : engaged in, involved in, caught up in. Le participe peut ouvrir la phrase (Engaged since July in…, Having been engaged…), ou on écrit une relative au present perfect (which has been engaged in).",
          "ok": [
            "(engaged|involved|embroiled|caught up|locked|stuck|bogged down|immersed|absorbed|mired) ((since|for)( last)? july )?in",
            "(has|had|having) been (running|conducting|holding|carrying out|leading|pursuing|working on|working through|going through|handling) (since( last)? july )?(a|this|the)",
            "(has|had|having) been (engaged|involved|embroiled|caught up|locked|stuck|bogged down|immersed|mired)"
          ],
          "fautes": [
            {
              "re": [
                "(is|are|was) (engaged|involved|embroiled|caught up|locked|stuck|bogged down|immersed|mired) since"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "is engaged since July",
              "juste": "has been engaged since July",
              "pourquoi": "Avec since (depuis + point de départ), l'action commencée dans le passé et toujours en cours se met au present perfect : has been engaged since July. Le présent simple is engaged since est une faute typique de francophone.",
              "regle": "Depuis + date : <b>present perfect</b> (has been engaged since July).",
              "ex": "The Council has been divided since July.",
              "exfr": "Le Conseil est divisé depuis juillet.",
              "lecon": {
                "n": 15,
                "ancre": "since-detail",
                "titre": "Since + point de départ"
              },
              "carte": {
                "fr": "est engagé depuis juillet",
                "en": "has been engaged since July"
              },
              "test": "The Council is engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, and seems to be deadlocked."
            },
            {
              "re": [
                "(engaged|involved) (since( last)? july )?(into|on|at|within) (a|this|the) (complex|complicated|selection)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "engaged into a process",
              "juste": "engaged in a process",
              "pourquoi": "On est engagé dans un processus : engaged in (ou involved in). Into marque un mouvement vers l'intérieur ; ici, le Conseil est déjà dans le processus.",
              "regle": "Engagé dans : <b>engaged in</b>, <b>involved in</b>.",
              "ex": "The two sides are engaged in talks.",
              "exfr": "Les deux camps sont engagés dans des discussions.",
              "carte": {
                "fr": "engagé dans",
                "en": "engaged in, involved in"
              },
              "test": "Engaged since July into a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            }
          ]
        },
        {
          "fr": "depuis juillet",
          "en": "since July",
          "pts": 0.5,
          "pourquoi": "Depuis + point de départ (un mois, une date) : since July. For se réserve à une durée (for five months).",
          "ok": [
            "since( last| early| mid)? july",
            "since the (beginning|start|middle) of july"
          ],
          "fautes": [
            {
              "re": [
                "for( last)? july",
                "depuis july",
                "(from|during) july (in|on)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "for July",
              "juste": "since July",
              "pourquoi": "For introduit une durée (for five months) ; since introduit le point de départ de l'action (since July). Juillet est un point de départ : since July.",
              "regle": "<b>since</b> + point de départ, <b>for</b> + durée.",
              "ex": "The process has lasted for five months, since July.",
              "exfr": "Le processus dure depuis cinq mois, depuis juillet.",
              "lecon": {
                "n": 15,
                "ancre": "since-detail",
                "titre": "Since + point de départ"
              },
              "carte": {
                "fr": "depuis juillet",
                "en": "since July (for + durée)"
              },
              "test": "Engaged for July in a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            }
          ]
        },
        {
          "fr": "un processus de sélection complexe",
          "en": "a complex selection process",
          "pts": 0.5,
          "pourquoi": "Processus : process (le mot anglais n'a pas de -us). Le nom selection se place devant process comme un adjectif (a selection process) et complex devant le tout : a complex selection process.",
          "ok": [
            "(a|an|this|the) (complex|complicated|intricate|convoluted|difficult|lengthy and complex|long and complex|long and complicated|lengthy|tortuous) (selection|appointment|nomination|vetting|selecting|succession) process",
            "(a|the|this) (complex|complicated|intricate) process of (selection|selecting|choosing)"
          ],
          "fautes": [
            {
              "re": [
                "process(us)? (of selection |of selecting )?(complex|complicated)",
                "selection process complex"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a selection process complex",
              "juste": "a complex selection process",
              "pourquoi": "L'adjectif complex se place devant le groupe du nom, avant selection process. Placé après, il suit l'ordre du français.",
              "regle": "Adjectif + nom + nom : <b>a complex selection process</b>.",
              "ex": "It is a long and complex process.",
              "exfr": "C'est un processus long et complexe.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "un processus complexe",
                "en": "a complex process"
              },
              "test": "Engaged since July in a selection process complex to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            },
            {
              "re": [
                "processus",
                "proces"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "a processus",
              "juste": "a process",
              "pourquoi": "Processus se dit process en anglais, sans la terminaison latine -us du français. Le pluriel est processes.",
              "regle": "Un processus : <b>a process</b> (pluriel processes).",
              "ex": "The selection process began in July.",
              "exfr": "Le processus de sélection a commencé en juillet.",
              "carte": {
                "fr": "un processus",
                "en": "a process"
              },
              "test": "Engaged since July in a complex selection processus to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            }
          ]
        },
        {
          "fr": "pour succéder au Portugais Antonio Guterres,",
          "en": "to succeed Portugal's Antonio Guterres",
          "pts": 1,
          "pourquoi": "Succéder à quelqu'un : to succeed someone, sans préposition (ou to replace, to find a successor to). Le Portugais Antonio Guterres : Portugal's Antonio Guterres, Portuguese diplomat Antonio Guterres ou Antonio Guterres of Portugal.",
          "ok": [
            "(to|in order to|meant to|designed to|aimed at|aiming to|so as to) (succeed|replace|find a successor (to|for)|choose a successor (to|for|of)|pick a successor (to|for)|appoint a successor (to|for)|select a successor (to|for)|name a successor (to|for)|designate a successor (to|for)|choose the successor (to|of)|find the successor (to|of)|elect a successor (to|for)) (the portuguese |portuguese |portugal's |the portuguese diplomat |portuguese diplomat |portuguese politician |former portuguese prime minister |the portuguese politician )?(antonio )?guterres"
          ],
          "fautes": [
            {
              "re": [
                "(succeed|succeeding|succeeded) (to|at) (the |portugal's )?(portuguese |portugal )?(antonio|guterres)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "to succeed to Antonio Guterres",
              "juste": "to succeed Antonio Guterres",
              "pourquoi": "To succeed someone se construit directement, sans préposition : to succeed Guterres. To succeed to veut dire « hériter de » (to succeed to the throne) et ne s'emploie pas avec une personne.",
              "regle": "Succéder à quelqu'un : <b>to succeed someone</b> (sans to).",
              "ex": "Who will succeed Guterres?",
              "exfr": "Qui succédera à Guterres ?",
              "carte": {
                "fr": "succéder à quelqu'un",
                "en": "to succeed someone (sans to)"
              },
              "test": "Engaged since July in a complex selection process to succeed to Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            },
            {
              "re": [
                "(the |of |to )?portugal (antonio|guterres)",
                "portugais",
                "portuguais"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the Portugal Antonio Guterres",
              "juste": "Portugal's Antonio Guterres",
              "pourquoi": "Portugal est le nom du pays ; l'adjectif de nationalité est Portuguese. On écrit Portuguese diplomat Antonio Guterres, ou, avec le pays, Portugal's Antonio Guterres (génitif).",
              "regle": "Le Portugais X : <b>Portugal's X</b>, <b>Portuguese diplomat X</b>.",
              "ex": "Portugal's prime minister praised the choice.",
              "exfr": "Le Premier ministre portugais a salué ce choix.",
              "carte": {
                "fr": "le Portugais Antonio Guterres",
                "en": "Portugal's Antonio Guterres"
              },
              "test": "Engaged since July in a complex selection process to succeed the Portugal Antonio Guterres, whose term ends on December 31, the Council seems to be deadlocked."
            }
          ]
        },
        {
          "fr": "dont le mandat s'achève le 31 décembre,",
          "en": "whose term ends on December 31",
          "pts": 1,
          "pourquoi": "Dont + nom (le mandat de Guterres) : whose, suivi directement du nom, sans article (whose term). Le mandat d'un dirigeant : term (of office). S'achever : to end, to expire, to come to an end ; le présent suffit pour une échéance fixée (whose term ends).",
          "ok": [
            "(whose|his) (term|mandate|term of office|tenure|second term|mandate as secretary general|term as secretary general) (ends|will end|expires|will expire|comes to an end|will come to an end|is ending|is due to end|is set to end|runs out|will run out|finishes|draws to a close|is coming to an end|concludes)( on)? (december (the )?(31(st)?|30 first)|(the )?(31(st)?|30 first) (of )?december|new year's eve)",
            "(whose|his) (term|mandate|term of office|tenure|second term) (ends|expires|comes to an end|runs out)( at the end of| on| at)? (december|the end of december|the end of the year)"
          ],
          "fautes": [
            {
              "re": [
                "of (whom|which) the (term|mandate|tenure)",
                "(which|whom|who|who is|whose the|whom the|of who) (term|mandate|tenure|second term)",
                "the (term|mandate) of (whom|which)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "of whom the term",
              "juste": "whose term",
              "pourquoi": "Dont exprimant la possession (le mandat de Guterres) se traduit par whose, suivi directement du nom, sans article : whose term. Of whom the term calque le français, et who's (who is) n'est pas un relatif de possession.",
              "regle": "Dont + nom : <b>whose + nom</b>, sans article (whose term).",
              "ex": "Guterres, whose second term ends this month, steps down.",
              "exfr": "Guterres, dont le second mandat s'achève ce mois-ci, s'en va.",
              "lecon": {
                "n": 26,
                "ancre": "whose",
                "titre": "Whose et dont"
              },
              "carte": {
                "fr": "dont le mandat",
                "en": "whose term"
              },
              "test": "Engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, of whom the term ends on December 31, the Council seems to be deadlocked."
            },
            {
              "re": [
                "(term|mandate|tenure) (achieves|achieve|achieved|is achieved|will achieve|is achieving)"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "whose term achieves",
              "juste": "whose term ends",
              "pourquoi": "Faux ami : to achieve veut dire « réussir, atteindre (un but) », jamais « s'achever ». Pour une fin, l'anglais dit to end, to expire ou to come to an end.",
              "regle": "S'achever : <b>to end</b>, <b>to expire</b> (to achieve = atteindre).",
              "ex": "His contract expires in June.",
              "exfr": "Son contrat s'achève en juin.",
              "carte": {
                "fr": "s'achever",
                "en": "to end, to expire (to achieve = atteindre)"
              },
              "test": "Engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, whose term achieves on December 31, the Council seems to be deadlocked."
            }
          ]
        },
        {
          "fr": "le Conseil semble être dans l'impasse.",
          "en": "the Council seems to be deadlocked",
          "pts": 0.5,
          "pourquoi": "Sembler être : to seem to be, to appear to be (verbe + to). Dans l'impasse, bloqué faute d'accord : deadlocked, at an impasse, at a standstill.",
          "ok": [
            "(the |this |the security )?council (seems|appears|looks) (to be )?(deadlocked|at an impasse|at a standstill|in a deadlock|at a deadlock|stuck|gridlocked|in an impasse|at a stalemate|in a stalemate|in deadlock|in gridlock|paralyzed|blocked|stalled)",
            "(the |this |the security )?council (seems|appears) to (have reached|have hit|be in|have come to|have run into|be facing) (a|an) (impasse|deadlock|stalemate|dead end|standstill)",
            "(it|and it|and) (seems|appears) (to be )?(deadlocked|at an impasse|at a standstill|in a deadlock|stuck|gridlocked|at a stalemate|paralyzed|blocked|stalled)",
            "(seems|appears|looks) (to be )?(deadlocked|at an impasse|at a standstill|in a deadlock|at a deadlock|stuck|gridlocked|in an impasse|at a stalemate|in a stalemate|in deadlock|in gridlock|paralyzed|blocked|stalled)",
            "(seems|appears) to (have reached|have hit|be in|have come to|have run into|be facing|have ground to) (a|an) (impasse|deadlock|stalemate|dead end|standstill|halt)",
            "(it seems|it appears) (that )?(the )?(security )?council (is|has been) (deadlocked|at an impasse|at a standstill|in a deadlock|stuck|gridlocked|at a stalemate)"
          ],
          "fautes": [
            {
              "re": [
                "(in|into|at) the impasse"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "to be in the impasse",
              "juste": "to be at an impasse",
              "pourquoi": "Impasse existe en anglais, mais on est at an impasse (avec at et l'article an), pas in the impasse. Le plus naturel pour une instance bloquée : deadlocked.",
              "regle": "Dans l'impasse : <b>deadlocked</b>, <b>at an impasse</b>.",
              "ex": "The talks are deadlocked.",
              "exfr": "Les négociations sont dans l'impasse.",
              "carte": {
                "fr": "être dans l'impasse",
                "en": "to be deadlocked, at an impasse"
              },
              "test": "Engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems to be in the impasse."
            },
            {
              "re": [
                "(seems|appears|seem|appear) (being|be|is) (deadlocked|at|in|stuck|blocked)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "seems being deadlocked",
              "juste": "seems to be deadlocked",
              "pourquoi": "To seem et to appear se construisent avec to suivi de la base verbale : seems to be. Seems being ou seems be n'existent pas.",
              "regle": "Sembler être : <b>to seem to be</b>.",
              "ex": "The process seems to be stalled.",
              "exfr": "Le processus semble être au point mort.",
              "carte": {
                "fr": "sembler être",
                "en": "to seem to be"
              },
              "test": "Engaged since July in a complex selection process to succeed Portugal's Antonio Guterres, whose term ends on December 31, the Council seems being deadlocked."
            }
          ]
        }
      ]
    },
    {
      "fr": "Faute d'accord entre les grandes puissances disposant d'un [[droit de veto]] (Chine, Etats-Unis, France, Russie, Royaume-Uni). Un onzième ((vote)) n'a ((toujours)) pas donné de vainqueur la semaine dernière.",
      "cartes": [
        {
          "id": "81105a6063",
          "fr": "un vote, un scrutin",
          "en": "a vote",
          "re": "(vote|votes|voting)"
        },
        {
          "id": "df55340f75",
          "fr": "encore, toujours",
          "en": "still",
          "re": "still"
        }
      ],
      "aides": [
        {
          "fr": "le droit de veto",
          "en": "the veto (power), the right of veto"
        }
      ],
      "proposition": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week.",
      "autres": [
        "This is due to a lack of consensus between the great powers with veto power (China, the US, France, Russia and the UK). Last week, an eleventh vote still did not produce a winner."
      ],
      "tests": [
        "In the absence of agreement among the big powers holding veto rights (China, the United States, France, Russia, the United Kingdom). An eleventh ballot still did not yield a winner last week.",
        "Because there is no agreement between the major powers that have the right of veto (China, the USA, France, Russia, Britain). Last week an 11th vote still failed to produce a winner."
      ],
      "morceaux": [
        {
          "fr": "Faute d'accord entre",
          "en": "For lack of agreement among",
          "pts": 1,
          "pourquoi": "Faute de : for lack of, for want of, in the absence of (ou because of a lack of). Un accord, une entente : agreement, consensus. Entre plusieurs : among, ou between (accepté pour plus de deux).",
          "ok": [
            "(this is |that is |it is |all )?(for|through|because of|due to|owing to|given|in view of|amid|with|from) (a |the )?(lack|absence) of (an |any )?(agreement|consensus|deal|accord|understanding) (between|among|amongst)",
            "(in the absence of|for want of|failing|without|with no|lacking|absent) (an |any |a )?(agreement|consensus|deal|accord) (between|among|amongst)",
            "(because|as|since) (there is|there has been|there was|there are) (still )?no (agreement|consensus|deal) (between|among|amongst)"
          ],
          "fautes": [
            {
              "re": [
                "(by|for|in|through|with) (the )?(fault|faute) of",
                "faute of",
                "faute d"
              ],
              "type": "gallicisme",
              "pts": 0.5,
              "faux": "by fault of agreement",
              "juste": "for lack of agreement",
              "pourquoi": "« Faute de » n'a rien à voir avec une faute (a fault, a mistake) : c'est un manque. L'anglais dit for lack of, for want of ou in the absence of.",
              "regle": "Faute de : <b>for lack of</b>, <b>in the absence of</b>.",
              "ex": "The talks collapsed for lack of agreement.",
              "exfr": "Les discussions ont échoué faute d'accord.",
              "carte": {
                "fr": "faute de",
                "en": "for lack of, in the absence of"
              },
              "test": "By fault of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            },
            {
              "re": [
                "(lacking|lacks) (of|in) (an |any )?(agreement|consensus)",
                "for lack in"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "lacking of agreement",
              "juste": "for lack of agreement",
              "pourquoi": "Le nom lack se construit avec of (a lack of agreement), mais le verbe to lack est transitif direct : lacking agreement, sans of. Lacking of mélange les deux.",
              "regle": "<b>a lack of</b> + nom, mais <b>to lack</b> + nom (sans of).",
              "ex": "The Council lacks a majority.",
              "exfr": "Le Conseil n'a pas de majorité.",
              "carte": {
                "fr": "manquer de (verbe)",
                "en": "to lack sth (sans of)"
              },
              "test": "Lacking of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            }
          ]
        },
        {
          "fr": "les grandes puissances disposant d'un droit de veto",
          "en": "the major powers that hold a veto",
          "pts": 1,
          "pourquoi": "Les grandes puissances : the major powers (ou the great powers, the big powers). Disposer d'un droit : to have, to hold, to wield. Le droit de veto : a veto, veto power, the right of veto. La participiale peut devenir une relative (that hold) ou with (the powers with veto power).",
          "ok": [
            "(the )?(great|major|big|main|leading|world|5|big 5|permanent) (powers|members|nations|countries) (that|which|who) (have|hold|wield|possess|enjoy|exercise|has) (a |the |their |veto )?(right of veto|veto right|veto rights|right to veto|veto power|veto powers|power of veto|veto)",
            "(the )?(great|major|big|main|leading|world|5|big 5|permanent) (powers|members|nations|countries) (with|holding|having|wielding|possessing|enjoying|endowed with|armed with) (a |the |their )?(right of veto|veto right|veto rights|right to veto|veto power|veto powers|power of veto|veto)",
            "(the )?(5 )?veto (wielding|holding) (great |major |big |permanent )?(powers|members)"
          ],
          "fautes": [
            {
              "re": [
                "(disposing|dispose|disposes|disposed) of"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "the great powers disposing of a veto",
              "juste": "the great powers that hold a veto",
              "pourquoi": "Faux ami : to dispose of veut dire « se débarrasser de, éliminer ». The powers disposing of a veto laisse croire que les puissances jettent leur droit de veto. Disposer de : to have, to hold.",
              "regle": "Disposer de : <b>to have</b>, <b>to hold</b> (to dispose of = se débarrasser de).",
              "ex": "Five countries hold a veto.",
              "exfr": "Cinq pays disposent d'un droit de veto.",
              "carte": {
                "fr": "disposer de (avoir)",
                "en": "to have, to hold (to dispose of = se débarrasser de)"
              },
              "test": "For lack of agreement among the major powers disposing of a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            },
            {
              "re": [
                "(greats|bigs|majors|grands|grandes) (powers|puissances)",
                "grand powers"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the greats powers",
              "juste": "the great powers",
              "pourquoi": "L'adjectif anglais est invariable : il ne prend jamais de s, même devant un nom pluriel. The great powers, the major powers.",
              "regle": "Adjectif <b>invariable</b> : the great powers.",
              "ex": "The major powers met in New York.",
              "exfr": "Les grandes puissances se sont réunies à New York.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "les grandes puissances",
                "en": "the great powers, the major powers"
              },
              "test": "For lack of agreement among the majors powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            },
            {
              "re": [
                "(law|laws) (of|to) veto",
                "veto law",
                "droit (of|de) veto"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "a law of veto",
              "juste": "a right of veto",
              "pourquoi": "Droit a deux sens : la loi (law) et le droit qu'on détient (a right). Ici, c'est une prérogative : a right of veto, ou simplement a veto, veto power.",
              "regle": "Le droit de veto : <b>a veto</b>, <b>veto power</b>, <b>the right of veto</b>.",
              "ex": "Russia used its veto again.",
              "exfr": "La Russie a de nouveau utilisé son droit de veto.",
              "carte": {
                "fr": "le droit de veto",
                "en": "the veto, veto power"
              },
              "test": "For lack of agreement among the major powers that hold a law of veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            }
          ]
        },
        {
          "fr": "(Chine, Etats-Unis, France, Russie, Royaume-Uni).",
          "en": "(China, the United States, France, Russia, the United Kingdom)",
          "pts": 0.5,
          "pourquoi": "Les noms de pays s'emploient sans article (China, France, Russia), sauf ceux qui contiennent un nom commun ou un pluriel : the United States, the United Kingdom (ou the US, the UK, Britain).",
          "ok": [
            "china (the )?(united states|us|usa|u s|u s a|united states of america|america) france russia (and )?(the )?(united kingdom|uk|u k|britain|great britain)"
          ],
          "fautes": [
            {
              "re": [
                "the (china|france|russia)\\b",
                "(china|france|russia) (and )?the (china|france|russia)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the China, the France",
              "juste": "China, France",
              "pourquoi": "La plupart des noms de pays s'emploient sans article en anglais : China, France, Russia. Seuls ceux qui contiennent un nom commun ou un pluriel prennent the : the United States, the United Kingdom.",
              "regle": "Noms de pays : <b>pas d'article</b>, sauf the United States, the UK.",
              "ex": "China and Russia vetoed the text.",
              "exfr": "La Chine et la Russie ont mis leur veto au texte.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "la Chine, la France, la Russie",
                "en": "China, France, Russia (sans the)"
              },
              "test": "For lack of agreement among the major powers that hold a veto (the China, the United States, the France, the Russia, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            },
            {
              "re": [
                "chine",
                "russie",
                "royaume uni",
                "etats unis",
                "states united",
                "united kingdoms"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "Chine, Russie",
              "juste": "China, Russia",
              "pourquoi": "Les noms de pays se traduisent : la Chine est China, la Russie Russia, le Royaume-Uni the United Kingdom (ou the UK), les États-Unis the United States.",
              "regle": "<b>China</b>, <b>Russia</b>, <b>the United Kingdom</b>, <b>the United States</b>.",
              "ex": "The UK and France backed the resolution.",
              "exfr": "Le Royaume-Uni et la France ont soutenu la résolution.",
              "carte": {
                "fr": "le Royaume-Uni",
                "en": "the United Kingdom, the UK"
              },
              "test": "For lack of agreement among the major powers that hold a veto (Chine, the United States, France, Russie, the United Kingdom). An eleventh vote still failed to produce a winner last week."
            }
          ]
        },
        {
          "fr": "Un onzième vote",
          "en": "An eleventh vote",
          "pts": 0.5,
          "pourquoi": "Onzième : eleventh (abrégé 11th), un ordinal, pas un cardinal (eleven). Devant le son « i », l'article est an : an eleventh vote. Un tour de scrutin : a vote, a ballot (ou a straw poll, le vote indicatif du Conseil).",
          "ok": [
            "(an|the|a) (eleventh|11th) (vote|ballot|round of voting|round of votes|straw poll|round|poll)",
            "(an|the|a) (eleventh|11th) (straw )?(vote|ballot|poll)"
          ],
          "fautes": [
            {
              "re": [
                "(an|a|the) 11 (vote|ballot|round|poll|straw)",
                "(11st|11nd|11rd|11eme|11e|onzieme|elevenst|elevenh|elevenieth|elevens) (vote|ballot|round|poll|straw)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "an eleven vote",
              "juste": "an eleventh vote",
              "pourquoi": "Onzième est un ordinal : eleventh (11th), formé avec -th comme fourth ou seventh. Eleven (11) est un cardinal : an eleven vote voudrait dire « un vote de onze ».",
              "regle": "Onzième : <b>eleventh</b> (11th).",
              "ex": "It was the twelfth meeting of the year.",
              "exfr": "C'était la douzième réunion de l'année.",
              "lecon": {
                "n": 11,
                "ancre": "cardinaux-ordinaux",
                "titre": "Les ordinaux : 1st, 2nd, 3rd, 21st, 31st"
              },
              "carte": {
                "fr": "onzième",
                "en": "eleventh (11th)"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleven vote still failed to produce a winner last week."
            },
            {
              "re": [
                "a (eleventh) (vote|ballot|round|poll|straw)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a eleventh vote",
              "juste": "an eleventh vote",
              "pourquoi": "L'article a devient an devant un son de voyelle : eleventh commence par le son « i », donc an eleventh vote, comme an election.",
              "regle": "<b>an</b> devant un son de voyelle : an eleventh vote.",
              "ex": "It was an eighth attempt.",
              "exfr": "C'était une huitième tentative.",
              "lecon": {
                "n": 4,
                "ancre": "a-an",
                "titre": "A ou an"
              },
              "carte": {
                "fr": "un onzième",
                "en": "an eleventh"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). A eleventh vote still failed to produce a winner last week."
            }
          ]
        },
        {
          "fr": "n'a toujours pas donné de vainqueur",
          "en": "still failed to produce a winner",
          "pts": 0.5,
          "pourquoi": "Toujours pas : still… not (still devant le verbe, ou not… yet). Donner un résultat, un vainqueur : to produce, to yield (to give ne se dit pas). Ou : still did not produce a winner, still produced no winner.",
          "ok": [
            "(still )?(failed|has failed|had failed|has still failed|had still failed) to (produce|yield|find|deliver|elect|result in|bring|throw up|pick|determine|designate|choose) (a|any|the) (winner|victor|clear winner|successor|candidate)",
            "(still )?(did not|has not|had not|has still not|had still not|did still not) (produce|yielded|produced|yield|deliver|delivered|result in|resulted in|bring|brought|find|found|elect|elected|throw up|thrown up|determine|determined) (a|any|the) (winner|victor|clear winner)( either| yet)?",
            "(still )?(produced|yielded|gave|delivered|brought|resulted in|ended with|ended in) no (winner|victor|clear winner)",
            "(there was|there is|there has been) still no (winner|victor|clear winner)"
          ],
          "fautes": [
            {
              "re": [
                "always (not|failed|did not|has not|had not|produced no)",
                "(did|has|had) not always (produce|produced|yield|yielded|give|given)",
                "(did|has|had) (always )?never (produce|produced|yield|yielded)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "has always not produced",
              "juste": "still failed to produce",
              "pourquoi": "« Toujours pas » marque une attente qui dure : c'est still (still failed, still has not produced). Always veut dire « tout le temps, à chaque fois » : always failed dit que tous les votes ont toujours échoué, depuis toujours.",
              "regle": "Toujours pas : <b>still… not</b> (always = tout le temps).",
              "ex": "The Council still has not agreed.",
              "exfr": "Le Conseil ne s'est toujours pas mis d'accord.",
              "carte": {
                "fr": "toujours pas",
                "en": "still… not"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote always failed to produce a winner last week."
            },
            {
              "re": [
                "(gave|give|given|giving) (a|any|no|the) (winner|victor|vainqueur)",
                "(did not|has not|had not|still not) (give|given|gave) (a|any|the) (winner|victor)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "did not give a winner",
              "juste": "did not produce a winner",
              "pourquoi": "Un vote ne « donne » pas de vainqueur en anglais : to give a winner est un calque. On dit qu'un scrutin produces ou yields a winner, ou qu'il ends without a winner.",
              "regle": "Donner un vainqueur : <b>to produce a winner</b>, <b>to yield a winner</b>.",
              "ex": "The vote produced no clear winner.",
              "exfr": "Le vote n'a pas donné de vainqueur net.",
              "carte": {
                "fr": "donner un vainqueur (un vote)",
                "en": "to produce a winner"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still did not give a winner last week."
            },
            {
              "re": [
                "(did|has|had|does) not still (produce|produced|yield|yielded|give|given|deliver|delivered)",
                "(failed|has failed|had failed) still to"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "did not still produce",
              "juste": "still did not produce",
              "pourquoi": "Dans une phrase négative, still se place devant l'auxiliaire : it still did not produce, it still has not produced. Not still ne se dit pas (on pourrait dire has not produced… yet).",
              "regle": "Toujours pas : <b>still + auxiliaire + not</b> (still did not).",
              "ex": "He still has not replied.",
              "exfr": "Il n'a toujours pas répondu.",
              "carte": {
                "fr": "toujours pas (place de still)",
                "en": "still did not, still has not"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote did not still produce a winner last week."
            }
          ]
        },
        {
          "fr": "la semaine dernière.",
          "en": "last week",
          "pts": 0.5,
          "pourquoi": "La semaine dernière : last week, sans article et sans préposition. Comme toute indication de temps passée et révolue, elle impose le prétérit (failed, did not produce).",
          "ok": [
            "last week",
            "the previous week",
            "the week before",
            "a week ago",
            "late last week",
            "earlier last week"
          ],
          "fautes": [
            {
              "re": [
                "the last week",
                "in the last week",
                "during the last week"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "the last week",
              "juste": "last week",
              "pourquoi": "La semaine dernière se dit last week, sans article. The last week (ou in the last week) veut dire « les sept derniers jours » ou « la dernière semaine » d'une période.",
              "regle": "La semaine dernière : <b>last week</b> (sans the).",
              "ex": "The vote took place last week.",
              "exfr": "Le vote a eu lieu la semaine dernière.",
              "lecon": {
                "n": 9,
                "ancre": "temps-detail",
                "titre": "In, on, at : la position dans le temps"
              },
              "carte": {
                "fr": "la semaine dernière",
                "en": "last week (sans the)"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote still failed to produce a winner the last week."
            },
            {
              "re": [
                "(has|have) (still )?(not|failed|yet to|never) ([^ ]+ ){0,6}last week",
                "(has|have) (still )?(not|failed|yet to|never) ([^ ]+ ){0,6}(the previous week|the week before)"
              ],
              "type": "grammaire",
              "pts": 0.5,
              "faux": "has still not produced a winner last week",
              "juste": "still did not produce a winner last week",
              "pourquoi": "Last week est un repère passé et révolu : il impose le prétérit (still did not produce, still failed). Le present perfect relie le passé au présent et ne s'emploie jamais avec last week, yesterday ou une date.",
              "regle": "Last week, yesterday, ago : <b>prétérit</b>.",
              "ex": "The Council met last week.",
              "exfr": "Le Conseil s'est réuni la semaine dernière.",
              "lecon": {
                "n": 14,
                "ancre": "comparaison",
                "titre": "Present perfect ou prétérit"
              },
              "carte": {
                "fr": "n'a pas donné la semaine dernière",
                "en": "did not produce last week (prétérit)"
              },
              "test": "For lack of agreement among the major powers that hold a veto (China, the United States, France, Russia, the United Kingdom). An eleventh vote has still not produced a winner last week."
            }
          ]
        }
      ]
    },
    {
      "fr": "Les Nations unies sont actuellement confrontées à des difficultés financières et à une crise de légitimité, critiquées [[jusqu'en leur sein]], notamment par l'administration Trump.",
      "cartes": [],
      "aides": [
        {
          "fr": "jusqu'en leur sein (même de l'intérieur)",
          "en": "even from within"
        }
      ],
      "proposition": "The United Nations is currently facing financial difficulties and a crisis of legitimacy, criticized even from within, notably by the Trump administration.",
      "autres": [
        "The UN is currently grappling with financial problems and a legitimacy crisis, and is being criticized even from within its own ranks, in particular by the Trump administration."
      ],
      "tests": [
        "At present, the United Nations is confronted with financial difficulties and a crisis of legitimacy; it is criticised even internally, especially by the Trump administration.",
        "The United Nations are currently facing budgetary problems and a legitimacy crisis, attacked even from within, particularly by the Trump administration."
      ],
      "morceaux": [
        {
          "fr": "Les Nations unies sont… confrontées à",
          "en": "The United Nations is facing",
          "pts": 0.5,
          "pourquoi": "Les Nations unies : the United Nations (ou the UN), le plus souvent au singulier (the UN is), le pluriel restant accepté. Être confronté à : to face, to be facing, to be confronted with, to grapple with.",
          "ok": [
            "(the )?(united nations|un|u n) (is|are) (currently |now |presently |also )?(facing|confronting|confronted (with|by)|faced with|grappling with|dealing with|struggling with|experiencing|going through|beset by|plagued by|up against|battling|weathering|in the grip of|hit by|mired in|caught in)",
            "(the )?(united nations|un|u n) (currently |now |presently )?(faces|face|confronts|confront|has to deal with|have to deal with|has to contend with|have to contend with|is dealing with)",
            "(the )?(united nations|un|u n) (has|have) (currently )?(been facing|been confronted with|been grappling with|been struggling with)"
          ],
          "fautes": [
            {
              "re": [
                "(confronted|confronting|faced|facing|confront|confronts|face|faces|confrontated) (to|at)( a| an| the)? (financial|budgetary|serious|severe|deep|difficulties|problems|a|an)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "confronted to difficulties",
              "juste": "confronted with difficulties",
              "pourquoi": "Être confronté à se dit to be confronted with (ou faced with), jamais to : c'est l'une des fautes les plus fréquentes. Le plus simple : to face difficulties, sans préposition.",
              "regle": "Être confronté à : <b>to face</b>, <b>to be confronted with</b>.",
              "ex": "The agency is facing a funding gap.",
              "exfr": "L'agence est confrontée à un manque de financement.",
              "carte": {
                "fr": "être confronté à",
                "en": "to face, to be confronted with"
              },
              "test": "The United Nations is currently confronted to financial difficulties and a crisis of legitimacy, criticized even from within, notably by the Trump administration."
            },
            {
              "re": [
                "nations unies",
                "nations united",
                "unites nations",
                "the united nation (is|are|has|have|currently|faces|face)",
                "(the )?nations (unie|unies|united)"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "the Nations United",
              "juste": "the United Nations",
              "pourquoi": "Le nom officiel de l'organisation est the United Nations (adjectif devant le nom, nations au pluriel), abrégé en the UN.",
              "regle": "Les Nations unies : <b>the United Nations</b>, <b>the UN</b>.",
              "ex": "The United Nations has 193 member states.",
              "exfr": "Les Nations unies comptent 193 États membres.",
              "carte": {
                "fr": "les Nations unies",
                "en": "the United Nations, the UN"
              },
              "test": "The Nations United is currently facing financial difficulties and a crisis of legitimacy, criticized even from within, notably by the Trump administration."
            }
          ]
        },
        {
          "fr": "actuellement",
          "en": "currently",
          "pts": 0.5,
          "pourquoi": "Actuellement, en ce moment : currently, at present, now, at the moment. Faux ami classique : actually veut dire « en fait, en réalité ».",
          "ok": [
            "currently",
            "presently",
            "at present",
            "at the moment",
            "right now",
            "now",
            "these days",
            "today",
            "at this time"
          ],
          "fautes": [
            {
              "re": [
                "actually",
                "actualy",
                "actuellement",
                "actualement"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "actually facing",
              "juste": "currently facing",
              "pourquoi": "Faux ami : actually veut dire « en fait, en réalité ». The UN is actually facing difficulties signifie « en fait, l'ONU a des difficultés ». Actuellement se dit currently, at present ou now.",
              "regle": "Actuellement : <b>currently</b>, <b>at present</b> (actually = en fait).",
              "ex": "The UN is currently short of funds.",
              "exfr": "L'ONU manque actuellement de fonds.",
              "carte": {
                "fr": "actuellement",
                "en": "currently (actually = en fait)"
              },
              "test": "The United Nations is actually facing financial difficulties and a crisis of legitimacy, criticized even from within, notably by the Trump administration."
            }
          ]
        },
        {
          "fr": "des difficultés financières",
          "en": "financial difficulties",
          "pts": 0.5,
          "pourquoi": "Des difficultés financières : financial difficulties (ou financial problems, a funding crisis), sans article, puisque « des » est l'article indéfini pluriel. L'adjectif, invariable, se place devant le nom.",
          "ok": [
            "(financial|budgetary|budget|funding|money|cash|fiscal|financing) (difficulties|problems|troubles|woes|strains|hardship|hardships|trouble|struggles|constraints|crisis|shortfalls|shortages|issues|challenges|pressures)",
            "(a )?(severe |serious |deep )?(cash|liquidity|funding|budget|financial) (crunch|crisis|squeeze)"
          ],
          "fautes": [
            {
              "re": [
                "(facing|with|confronting|faces|face|by|experiencing|confronted to|confronted with|faced with|faced to) the (financial|budgetary|budget) (difficulties|problems|troubles)",
                "(facing|with|confronting|faces|face|experiencing) (some|of the|of) (financial|budgetary) (difficulties|problems)"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "facing the financial difficulties",
              "juste": "facing financial difficulties",
              "pourquoi": "« Des » est ici l'article indéfini pluriel : en anglais, il disparaît (article zéro). The financial difficulties désignerait des difficultés précises, déjà mentionnées.",
              "regle": "Des + nom pluriel : <b>article zéro</b> (financial difficulties).",
              "ex": "Many countries face economic problems.",
              "exfr": "De nombreux pays sont confrontés à des problèmes économiques.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "des difficultés",
                "en": "difficulties (sans article)"
              },
              "test": "The United Nations is currently facing the financial difficulties and a crisis of legitimacy, criticized even from within, notably by the Trump administration."
            },
            {
              "re": [
                "difficulties financial",
                "financials (difficulties|problems|troubles)",
                "problems financial"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "difficulties financial",
              "juste": "financial difficulties",
              "pourquoi": "L'adjectif se place devant le nom et reste invariable : financial difficulties. Difficulties financial suit l'ordre du français ; financials est un nom (les résultats financiers d'une entreprise).",
              "regle": "Adjectif invariable, devant le nom : <b>financial difficulties</b>.",
              "ex": "The company reported financial losses.",
              "exfr": "L'entreprise a annoncé des pertes financières.",
              "lecon": {
                "n": 8,
                "ancre": "adjectif-position",
                "titre": "La place de l'adjectif épithète"
              },
              "carte": {
                "fr": "des difficultés financières",
                "en": "financial difficulties"
              },
              "test": "The United Nations is currently facing difficulties financial and a crisis of legitimacy, criticized even from within, notably by the Trump administration."
            }
          ]
        },
        {
          "fr": "et à une crise de légitimité,",
          "en": "and a crisis of legitimacy",
          "pts": 0.5,
          "pourquoi": "Une crise de légitimité : a crisis of legitimacy, ou a legitimacy crisis (le nom legitimacy placé devant crisis). Légitimité se dit legitimacy, de l'adjectif legitimate.",
          "ok": [
            "(a |an )?(legitimacy crisis|crisis of legitimacy|crisis of credibility and legitimacy|deep crisis of legitimacy|serious crisis of legitimacy|serious legitimacy crisis|deep legitimacy crisis)"
          ],
          "fautes": [
            {
              "re": [
                "legitimity",
                "legitimite",
                "legitimitee",
                "legitimation crisis",
                "legitimateness"
              ],
              "type": "barbarisme",
              "pts": 0.25,
              "faux": "a crisis of legitimity",
              "juste": "a crisis of legitimacy",
              "pourquoi": "Légitimité se dit legitimacy, formé sur legitimate (comme democracy sur democratic). Legitimity est un calque du français qui n'existe pas.",
              "regle": "Légitimité : <b>legitimacy</b>.",
              "ex": "The election lacked legitimacy.",
              "exfr": "L'élection manquait de légitimité.",
              "carte": {
                "fr": "la légitimité",
                "en": "legitimacy"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of legitimity, criticized even from within, notably by the Trump administration."
            },
            {
              "re": [
                "(crisis|crises) of (the )?legitimacy (crisis)",
                "a crisis of the legitimacy",
                "an legitimacy"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "a crisis of the legitimacy",
              "juste": "a crisis of legitimacy",
              "pourquoi": "Legitimacy est ici un nom abstrait pris dans un sens général : pas d'article, a crisis of legitimacy. The legitimacy renverrait à une légitimité précise, déjà nommée.",
              "regle": "Nom abstrait au sens général : <b>article zéro</b> (a crisis of legitimacy).",
              "ex": "Trust is essential in politics.",
              "exfr": "La confiance est essentielle en politique.",
              "lecon": {
                "n": 4,
                "ancre": "zero-article",
                "titre": "L'article zéro"
              },
              "carte": {
                "fr": "une crise de légitimité",
                "en": "a crisis of legitimacy (sans the)"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of the legitimacy, criticized even from within, notably by the Trump administration."
            }
          ]
        },
        {
          "fr": "critiquées jusqu'en leur sein,",
          "en": "criticized even from within",
          "pts": 1,
          "pourquoi": "Critiqué : criticized (criticised en britannique), ou under fire. Jusqu'en leur sein, même de l'intérieur : even from within, even internally, even from within its own ranks. Even rend le « jusque » (le comble : même les siens la critiquent).",
          "ok": [
            "(criticized|attacked|denounced|faulted|condemned|censured|blamed|critiqued|challenged|questioned|under fire|coming under fire|facing criticism|subject to criticism|the target of criticism|the object of criticism|the subject of criticism|criticism) (even |including |right |that comes |coming )?(from within|internally|from inside|from the inside|from within (its|their) (own )?(ranks|walls|membership|house|organization)|within (its|their) own (ranks|walls|membership)|from (its|their) own (ranks|members|member states|membership|camp)|by (its|their) own (members|member states|ranks)|from (its|their) very (heart|core))",
            "(and )?(is |are |being |is being |are being )?(criticized|attacked|denounced|faulted|condemned|censured|blamed|critiqued|challenged|questioned|under fire|coming under fire|facing criticism|subject to criticism|the target of criticism|the object of criticism|the subject of criticism|criticism) (even )?by (its|their) own (members|member states|ranks|staff)",
            "(even )?(from )?within (its|their) (own )?(ranks|walls|membership)? ?(it is|they are|is|are)? ?(criticized|attacked|denounced|faulted|condemned|censured|blamed|critiqued|challenged|questioned|under fire|coming under fire|facing criticism|subject to criticism|the target of criticism|the object of criticism|the subject of criticism|criticism)"
          ],
          "fautes": [
            {
              "re": [
                "(breast|breasts|bosom|bosoms|sein|seins|chest)"
              ],
              "type": "faux-sens",
              "pts": 0.5,
              "faux": "criticized in their breast",
              "juste": "criticized even from within",
              "pourquoi": "Au sein de veut dire « à l'intérieur de, parmi les membres de » : rien à voir avec le corps. Breast ou bosom font rire un anglophone. On dit within (the UN), even from within, from its own ranks.",
              "regle": "Au sein de : <b>within</b> (jusqu'en leur sein : even from within).",
              "ex": "There are tensions within the government.",
              "exfr": "Il y a des tensions au sein du gouvernement.",
              "carte": {
                "fr": "au sein de",
                "en": "within"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of legitimacy, criticized even in their breast, notably by the Trump administration."
            },
            {
              "re": [
                "until (in|within|from|inside|into|their|its)",
                "till (in|within|from|inside)",
                "up to (in|within|inside) (their|its)"
              ],
              "type": "gallicisme",
              "pts": 0.25,
              "faux": "criticized until within",
              "juste": "criticized even from within",
              "pourquoi": "« Jusqu'en » ne marque pas ici le temps (until) mais un comble : la critique vient même de l'intérieur. L'anglais l'exprime avec even : even from within.",
              "regle": "Jusqu'en, jusque chez (un comble) : <b>even</b> (even from within).",
              "ex": "Even his allies criticized him.",
              "exfr": "Il a été critiqué jusque dans son propre camp.",
              "carte": {
                "fr": "jusque dans (un comble)",
                "en": "even (even from within)"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of legitimacy, criticized until within, notably by the Trump administration."
            }
          ]
        },
        {
          "fr": "notamment par l'administration Trump.",
          "en": "notably by the Trump administration",
          "pts": 1,
          "pourquoi": "Notamment : notably, particularly, in particular, especially, including. L'administration Trump : the Trump administration (le nom propre se place devant, comme un adjectif), ou the administration of Donald Trump.",
          "ok": [
            "(notably|particularly|especially|in particular|most notably|chiefly|not least|above all|including|mainly|principally|primarily|specifically|among others) (by |from )?the (trump administration|administration of (president |donald |president donald )?trump|us administration under (donald )?trump|trump's administration)",
            "(by |from )?the (trump administration|administration of (president |donald |president donald )?trump|trump's administration) (in particular|notably|among others|especially|above all|most of all)"
          ],
          "fautes": [
            {
              "re": [
                "(the |by the |by )?administration (of )?trump\\b(?! administration)",
                "administration trump"
              ],
              "type": "grammaire",
              "pts": 0.25,
              "faux": "the administration Trump",
              "juste": "the Trump administration",
              "pourquoi": "En anglais, le nom qui précise se place devant le nom principal : the Trump administration, the Biden administration. The administration Trump suit l'ordre du français.",
              "regle": "L'administration Trump : <b>the Trump administration</b>.",
              "ex": "The Biden administration paid its dues.",
              "exfr": "L'administration Biden a payé ses contributions.",
              "carte": {
                "fr": "l'administration Trump",
                "en": "the Trump administration"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of legitimacy, criticized even from within, notably by the administration Trump."
            },
            {
              "re": [
                "notoriously",
                "notorious",
                "namely",
                "notamment",
                "notament",
                "notably notably"
              ],
              "type": "faux-sens",
              "pts": 0.25,
              "faux": "notoriously by the Trump administration",
              "juste": "notably by the Trump administration",
              "pourquoi": "Notamment se dit notably, particularly ou in particular. Notoriously veut dire « de façon tristement célèbre » et namely « c'est-à-dire » (qui annonce une liste complète) : les deux changent le sens.",
              "regle": "Notamment : <b>notably</b>, <b>in particular</b> (namely = c'est-à-dire).",
              "ex": "Several countries, notably the US, cut their funding.",
              "exfr": "Plusieurs pays, notamment les États-Unis, ont réduit leur financement.",
              "carte": {
                "fr": "notamment",
                "en": "notably, in particular"
              },
              "test": "The United Nations is currently facing financial difficulties and a crisis of legitimacy, criticized even from within, notoriously by the Trump administration."
            }
          ]
        }
      ]
    }
  ],
  "difficulte": {
    "note": 4
  },
  "image": {
    "src": "flashcards/themes/images/2026-12-24-pollard-onu.webp",
    "alt": "Catherine Pollard, lunettes et robe bleue, parle à la tribune de marbre vert de l'Assemblée générale des Nations unies",
    "legende": "Catherine Pollard à la tribune de l'Assemblée générale des Nations unies, à New York.",
    "credit": "Charly Triballeau / AFP, via franceinfo"
  }
};
