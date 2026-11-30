# -*- coding: utf-8 -*-
"""Mise à jour du 30/11/2026 (veille X et presse, du 28/11, 8 h, au 30/11, 8 h 30, heure de Paris).
Messages X lus le 30/11/2026 sur les comptes officiels (API X, texte complet) ; heures de Paris.
Pages de presse relues le même jour.
« milices », « nervis », « fascistes rouges », « terrorisme », « néo-fascistes », « racistes »,
« saluts nazis », « laxisme migratoire », « malades » sont les mots des personnes citées,
pas ceux d'Onrecord."""

import sys

G = "Gaza – déclarations"
F = "France – normalisation de l'extrême droite"
NU = "Nuance / contexte"
V = "France – montée des violences"


def X(handle, pid):
    return "https://x.com/%s/status/%s" % (handle, pid)


U_FI_BIARRITZ = "https://www.franceinfo.fr/politique/violents-affrontements-sept-policiers-blesses-une-enquete-ouverte-ce-que-l-on-sait-de-la-manifestation-contre-le-banquet-du-canon-francais-a-biarritz_8305512.html"
U_F24_BIARRITZ = "https://www.france24.com/fr/info-en-continu/20261128-affrontements-en-marge-d-un-banquet-du-canon-fran%C3%A7ais-%C3%A0-biarritz-un-policier-bless%C3%A9"
U_FI_JEUNES = "https://www.franceinfo.fr/faits-divers/police/douze-personnes-ont-ete-interpellees-samedi-en-marge-du-meeting-de-marine-le-pen_8305590.html"

BIARRITZ = ("Contexte : le 28 novembre 2026 à Biarritz, une manifestation contre un banquet du Canon français, entreprise dont "
            "Pierre-Édouard Stérin est actionnaire, a donné lieu à des heurts ; la procureure de Bayonne compte sept policiers "
            "et cinq convives blessés et a ouvert une enquête pour violences aggravées (franceinfo, 29 novembre 2026). ")
CAEN = ("Selon franceinfo et l'AFP (France 24, 28 novembre 2026), une enquête a été ouverte en mai par le parquet de Caen après des signalements de saluts nazis "
        "et de propos xénophobes lors d'un banquet du 18 avril ; un cofondateur parle d'un « bras gauche levé » pendant la "
        "Marseillaise et dit « ne pas tolérer les nazis » ; les fondateurs réfutent toute étiquette politique. ")
JEUNES = ("Contexte : le 28 novembre 2026, la soirée de lancement du mouvement de jeunesse du RN à Paris a été perturbée ; "
          "douze personnes ont été interpellées (franceinfo, 29 novembre 2026). ")
ESPAGNE = ("Contexte : élections générales espagnoles du 29 novembre 2026, remportées par le Parti populaire (droite), "
           "dont la majorité dépend de Vox, parti allié du RN au sein du groupe des Patriotes pour l'Europe. ")


def apply(N, E, by, step, node, link, st):
    by.update({n["id"]: n for n in N})

    def add(pid, rows):
        # Fiche absente (ex. fiche automatique hors du build, comme dans les tests
        # avec une autre file ONRECORD_AUTO_JSON) : on saute, sans casser le build.
        n = by.get(pid)
        if n is None:
            print("v71 : fiche absente, phrases non appliquées :", pid, file=sys.stderr)
            return
        seen = {s.get("quote") for s in n.get("statements") or []}
        for row in rows:
            quote, date, medium, url, theme, section = row[:6]
            if quote in seen:
                continue
            s = {"quote": quote, "date": date, "medium": medium, "url": url,
                 "theme": theme, "section": section}
            n.setdefault("statements", []).append(s)
            seen.add(quote)
            if section not in n.setdefault("sections", []):
                n["sections"].append(section)

    def add_step(pid, s):
        n = by.get(pid)
        if n is None:
            print("v71 : fiche absente, étape non appliquée :", pid, file=sys.stderr)
            return
        ps = n.setdefault("parcours", [])
        if any(p.get("date") == s["date"] and p.get("title") == s["title"] for p in ps):
            return
        ps.append(s)

    # --- Espagne : réactions aux élections du 29/11 ---
    add("marine-le-pen", [
        ("J’adresse mes plus chaleureuses félicitations à @Santi_ABASCAL et à l’ensemble des militants et électeurs de @vox_es pour le résultat historique obtenu lors des élections générales espagnoles du 29 novembre.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@MLP_officiel), 29 novembre 2026, 23:21, heure de Paris. Elle ajoute : « Ce scrutin confirme qu’une vague patriote traverse l’Europe » et « Au sein du groupe des Patriotes pour l’Europe, le Rassemblement national et Vox travaillent ensemble ».",
         X("MLP_officiel", "2127166099586494960"), F, "france"),
    ])
    add("marion-marechal", [
        ("Nos amis de Vox seront indispensables à la formation d’un gouvernement et veilleront à ce que les promesses de rupture soient tenues.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@MarionMarechal), 29 novembre 2026, 22:39, heure de Paris. Elle y félicite Alberto Núñez Feijóo et « mon ami » Santiago Abascal.",
         X("MarionMarechal", "2127155398687830484"), F, "france"),
        ("Les mois à venir nous offrent une perspective politique absolument historique : la constitution d’un véritable arc latin et méditerranéen, réunissant l’Italie de Giorgia Meloni, l’Espagne et, nous l’espérons tous, la France de Marine Le Pen en 2027.",
         "2026-11-29",
         "Même message sur X (@MarionMarechal), 29 novembre 2026, 22:39, heure de Paris. Les chiffres et jugements sur Pedro Sánchez qui l'accompagnent sont les siens.",
         X("MarionMarechal", "2127155398687830484"), F, "france"),
    ])
    add("jordan-bardella", [
        ("Je félicite nos alliés de @vox_es et leur dirigeant @Santi_ABASCAL pour leur brillant résultat.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@J_Bardella), 29 novembre 2026, 22:34, heure de Paris. Il écrit aussi que Pedro Sánchez avait fait de son pays « l'une des portes d'entrée de l'immigration vers le continent européen » ; c'est son jugement.",
         X("J_Bardella", "2127154274001981921"), F, "france"),
    ])
    add("eric-ciotti", [
        ("Lorsqu’on casse le ridicule cordon sanitaire en faisant l’union des droites, la gauche perd et nos nations retrouvent le chemin de la sécurité, de la souveraineté  et de la prospérité !",
         "2026-11-30",
         ESPAGNE + "Message sur X (@eciotti), 30 novembre 2026, 07:35, heure de Paris. Il commence par : « La victoire de l’union des droites en Espagne est un magnifique signal pour la France et l’Europe ! » Éric Ciotti préside l'UDR, alliée du RN.",
         X("eciotti", "2127290307746177146"), F, "france"),
    ])
    add("bruno-retailleau", [
        ("La droite européenne de l'ordre, du travail et de la nation avance.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@BrunoRetailleau), 29 novembre 2026, 22:30, heure de Paris. Il félicite le Parti populaire et Alberto Núñez Feijóo, sans citer Vox, et parle d'« immigration incontrôlée » sous le gouvernement de Pedro Sánchez.",
         X("BrunoRetailleau", "2127153369055744505"), F, "france"),
    ])
    add("jean-luc-melenchon", [
        ("En Espagne, la droite ramène l'extrême droite au pouvoir. Tristesse totale.",
         "2026-11-30",
         ESPAGNE + "Message sur X (@JLMelenchon), 30 novembre 2026, 07:36, heure de Paris.",
         X("JLMelenchon", "2127290741882077368"), F, "france"),
    ])
    add("manon-aubry", [
        ("Partout en Europe, la déchéance des droites dites \"républicaines\" qui ouvrent la voie à l'extrême droite est sidérante.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@ManonAubryFr), 29 novembre 2026, 22:47, heure de Paris. Elle ajoute : « En France aussi, nous devons organiser la résistance face à l'extrême-droite. »",
         X("ManonAubryFr", "2127157602760994831"), F, "france"),
    ])
    add("emmanuel-macron", [
        ("Félicitations à Alberto Núñez Feijóo pour sa victoire. La France est prête à travailler ensemble pour une Europe plus forte et plus souveraine, fidèle à ses valeurs.",
         "2026-11-29",
         ESPAGNE + "Message sur X (@EmmanuelMacron), 29 novembre 2026, 23:19, heure de Paris. Il remercie aussi Pedro Sánchez ; Vox n'est pas cité.",
         X("EmmanuelMacron", "2127165576350990479"), NU, "france"),
    ])

    # --- Biarritz, banquet du Canon français (28/11) ---
    add("jordan-bardella", [
        ("Dissolution des milices rouges, placement des antifa sur la liste des organisations terroristes, répression maximum contre tous ceux qui attentent à la vie d'un représentant de l'Etat : nous stopperons cette extrême gauche qui menace la paix civile.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@J_Bardella), 28 novembre 2026, 14:26, heure de Paris.",
         X("J_Bardella", "2126669060737839570"), V, "france"),
    ])
    add("eric-zemmour", [
        ("Si l’on nous avait dit, il y a vingt ans, que manger français vous vaudrait d’être catalogué à l’extrême droite et de devenir une cible, personne ne l’aurait cru.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@ZemmourEric), 28 novembre 2026, 13:17, heure de Paris. Il conclut : « Nous dissoudrons ces organisations d’extrême gauche. »",
         X("ZemmourEric", "2126651814221095157"), V, "france"),
        ("Ce mot est devenu une insulte, un permis d’attaquer utilisé par une gauche sectaire et intolérante.",
         "2026-11-29",
         "Message sur X (@ZemmourEric), 29 novembre 2026, 19:01, heure de Paris. « Ce mot » désigne l'expression « extrême droite » : il écrit que « les antifas harcèlent mes meetings et mes séances de dédicaces, comme tous ceux qu’ils estiment d’extrême droite ».",
         X("ZemmourEric", "2127100724102451285"), F, "france"),
    ])
    add("marion-marechal", [
        ("Ce n’est ni plus ni moins qu’une forme de terrorisme.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@MarionMarechal), 28 novembre 2026, 18:58, heure de Paris, avec une vidéo. Elle parle de l'attaque des participants au banquet et écrit que « tous ceux qui alimentent la vindicte contre de simples convives doivent rendre des comptes ».",
         X("MarionMarechal", "2126737561326428267"), V, "france"),
    ])
    add("bruno-retailleau", [
        ("Les fascistes rouges qui terrorisent les participants des banquets du canon français doivent être identifiés, poursuivis et punis sévèrement.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@BrunoRetailleau), 28 novembre 2026, 17:54, heure de Paris.",
         X("BrunoRetailleau", "2126721498593235305"), V, "france"),
        ("Reprendre le contrôle de l'immigration, c'est aussi demander à ceux qui sollicitent un titre de séjour ou la nationalité française de contribuer davantage au coût de ces procédures.",
         "2026-11-28",
         "Message sur X (@BrunoRetailleau), 28 novembre 2026, 17:03, heure de Paris. Il annonce l'adoption par le Sénat, dans le budget 2027, de son amendement doublant les taxes sur les titres de séjour et portant à 1 000 € le droit de timbre des demandes de naturalisation ; le chiffre de 350 millions d'euros de recettes est le sien.",
         X("BrunoRetailleau", "2126708627436142795"), F, "france"),
    ])
    add("marine-le-pen", [
        ("Les graves violences d’extrême gauche, tout le temps, partout, en toutes occasions : les Français n’en peuvent plus et les pouvoirs publics doivent maintenant siffler la fin de la récréation.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@MLP_officiel), 28 novembre 2026, 15:08, heure de Paris.",
         X("MLP_officiel", "2126679700340973643"), V, "france"),
        ("Non @BFMTV, ce qui s’est passé hier, ce ne sont pas « des tensions en marge d’un meeting du RN ».",
         "2026-11-29",
         JEUNES + "Message sur X (@MLP_officiel), 29 novembre 2026, 18:00, heure de Paris. Elle poursuit : « Il s’agit d’agressions par des nervis d’extrême-gauche, dits antifas, contre des jeunes militants du Rassemblement national venus hier lancer notre mouvement de jeunesse pour la présidentielle. »",
         X("MLP_officiel", "2127085334152249409"), V, "france"),
        ("Le système est saturé, ce n’est pas une fatalité, c’est le résultat de décennies de laxisme migratoire et d’une politique d’asile, devenue une filière d’immigration incontrôlable.",
         "2026-11-29",
         "Message sur X (@MLP_officiel), 29 novembre 2026, 17:45, heure de Paris. Elle cite un rapport de la DREES (« DRESS » dans son message) selon lequel « 84 % des personnes accueillies dans les centres d’hébergement pour personnes en difficulté sociale sont de nationalité étrangère » ; le chiffre et sa lecture sont les siens, le rapport n'est pas lié.",
         X("MLP_officiel", "2127081629986296242"), F, "france"),
    ])
    add("eric-ciotti", [
        ("J’apporte tout mon soutiens aux jeunes UDR et RN attaqués par des milices d’ultra gauche hier soir pour la soirée des jeunes avec Marine.",
         "2026-11-29",
         JEUNES + "Message sur X (@eciotti), 29 novembre 2026, 16:57, heure de Paris. Il ajoute : « Les mêmes milices aux méthodes terroristes qui ont attaqué le canon français ! »",
         X("eciotti", "2127069375400149199"), V, "france"),
    ])
    add("david-lisnard", [
        ("Est-ce qu’on se rend compte du degré de tyrannie qu’essaient d’imposer en France ces néo-fascistes qui osent s’appeler « antifascistes » ?",
         "2026-11-28",
         BIARRITZ + "Message sur X (@davidlisnard), 28 novembre 2026, 16:39, heure de Paris.",
         X("davidlisnard", "2126702502045176106"), V, "france"),
    ])
    add("sarah-knafo", [
        ("Un journaliste qui met un signe égal entre les deux a choisi son camp, celui de l'extrême gauche, et doit être rappelé à l'ordre.",
         "2026-11-29",
         BIARRITZ + "Message sur X (@knafo_sarah), 29 novembre 2026, 14:00, heure de Paris. Elle reproche à franceinfo de parler du « très controversé » Canon français et à d'autres médias d'évoquer des échauffourées.",
         X("knafo_sarah", "2127024943808303479"), F, "france"),
    ])
    add("pascal-praud", [
        ("Ce ne sont pas des échauffourées entre participants et manifestants. Ce sont des attaques de militants d’extrême gauche contre de braves gens qui venaient dîner et passer une soirée à chanter des tubes de la variété française.",
         "2026-11-29",
         BIARRITZ + "Message sur X (@PascalPraud), 29 novembre 2026, 11:57, heure de Paris. Il commence par : « Sonia a trouvé les mots justes. »",
         X("PascalPraud", "2126994023264977221"), V, "france"),
    ])
    add("gilles-william-goldnadel", [
        ("Pour moi , ce sont simplement des racistes d’extrême - gauche anti français.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@GWGoldnadel), 28 novembre 2026, 19:11, heure de Paris. Il parle des « opposants violents au Canon français », que France Inter appelait « antifascistes », et ajoute : « Imaginez si de bons blancs s’en prenaient à une soirée couscous ? »",
         X("GWGoldnadel", "2126740897501221039"), F, "france"),
    ])
    add("jean-yves-le-gallou", [
        ("La stratégie de #dediabolisation est une catastrophe : elle offre la tranquillité hors période électorale et renforce la diabolisation en période électorale",
         "2026-11-28",
         "Message sur X (@jylgallou), 28 novembre 2026, 22:14, heure de Paris. Il commence par : « Le drame de la droite et du #Rn c’est de ne jamais cesser d’accepter les angles de diabolisation de la gauche. »",
         X("jylgallou", "2126786808805523657"), F, "france"),
    ])
    add("jean-philippe-tanguy", [
        ("Comme avec les violences subies par les personnes du Canon Français, la rédaction « numérique » de BFMTV gangrenée par les gauchistes banalise les agressions de la gauche, dissimule qu’ils appartiennent en partie à LFI.",
         "2026-11-29",
         JEUNES + "Message sur X (@JphTanguy), 29 novembre 2026, 11:59, heure de Paris. C'est son jugement sur la rédaction de BFMTV ; la réponse de la chaîne n'est pas citée ici.",
         X("JphTanguy", "2126994456389775560"), F, "france"),
    ])
    add("amine-el-khatmi", [
        ("Je voterai pour n’importe qui se trouvera face à ces malades !",
         "2026-11-29",
         BIARRITZ + "Message sur X (@Aminelkhatmi), 29 novembre 2026, 22:16, heure de Paris. La phrase précédente du message : « Les collabos des islamistes, qui charrient derrière eux la lie de ce pays, reprochent à de braves gens de se réunir pour danser et chanter. » Personne n'est nommé.",
         X("Aminelkhatmi", "2127149767612346484"), F, "france"),
    ])
    add("francois-xavier-bellamy", [
        ("Il est sidérant que le pouvoir laisse ces individus violents agir impunément et dicter leur loi.",
         "2026-11-28",
         BIARRITZ + "Message sur X (@fxbellamy), 28 novembre 2026, 14:16, heure de Paris. Il conclut : « Total soutien aux organisateurs du Canon français. »",
         X("fxbellamy", "2126666491839869139"), V, "france"),
    ])
    add("sebastien-chenu", [
        ("L’extrême gauche a décidé de faire peser, dans cette campagne présidentielle, un climat de violence.",
         "2026-11-29",
         JEUNES + "Message sur X (@sebchenu), 29 novembre 2026, 15:30, heure de Paris, extrait de son passage sur BFMTV (#BFMPolitique).",
         X("sebchenu", "2127047432261317066"), V, "france"),
    ])
    add("fabien-roussel", [
        ("Des propos racistes et des saluts nazis ont été constatés au « Canon Français » ; ils sont organisés par le milliardaire d’extrême droite Stérin.",
         "2026-11-29",
         CAEN + "Franceinfo écrit que Pierre-Édouard Stérin compte parmi les actionnaires de l'entreprise organisatrice. Message sur X (@Fabien_Roussel), 29 novembre 2026, 18:29, heure de Paris.",
         X("Fabien_Roussel", "2127092506785649115"), F, "france"),
    ])
    add("mathilde-panot", [
        ("Saluts nazis, agressions, insultes homophobes et racistes : voilà ce qu'est le Canon Français. Nous demandons l'interdiction des rassemblements du Canon Français.",
         "2026-11-29",
         CAEN + "Message sur X (@MathildePanot), 29 novembre 2026, 18:33, heure de Paris.",
         X("MathildePanot", "2127093645215936831"), F, "france"),
        ("Vos collègues journalistes de Belgique n'invitent pas l'extrême droite. Résultat : leur idéologie raciste ne prospère pas dans les médias.",
         "2026-11-29",
         "Message sur X (@MathildePanot), 29 novembre 2026, 18:51, heure de Paris, avec une vidéo. Elle ajoute : « Avec Jean-Luc Mélenchon, nous battrons l'extrême droite dans les urnes en 2027. »",
         X("MathildePanot", "2127098210875240834"), F, "france"),
        ("J'appelle à la libération immédiate de Hussam Abu Safiya, pédiatre et directeur de l'hôpital Nord de Gaza, qui fait partie des 95 personnels de santé emprisonnés illégalement dans des geôles israéliennes.",
         "2026-11-29",
         "Message sur X (@MathildePanot), 29 novembre 2026, 19:28, heure de Paris, Journée internationale de solidarité avec le peuple palestinien. Le chiffre de 95 personnels de santé et la qualification de la détention sont les siens.",
         X("MathildePanot", "2127107334048723352"), G, "gaza"),
    ])
    add("segolene-royal", [
        ("La théorie raciste du « grand remplacement » désigne un ennemi de l'intérieur et légitime le recours à la violence.",
         "2026-11-28",
         "Message sur X (@RoyalSegolene), 28 novembre 2026, 16:41, heure de Paris. Elle poursuit : « C’est en ce sens que l’extrême droite arme et prétend « nettoyer » en toute bonne conscience « patriote ». » C'est son jugement.",
         X("RoyalSegolene", "2126703123830079850"), F, "france"),
    ])
    add("gabriel-attal", [
        ("Éric Zemmour, c'est pas la droite, c'est l'extrême droite. Il est hors de question qu'il y participe.",
         "2026-11-28",
         "Message sur X (@GabrielAttal), 28 novembre 2026, 22:08, heure de Paris, extrait de son passage sur LCI. Il parle de la primaire qu'il propose « pour permettre d'éviter un deuxième tour entre l'extrême gauche et l'extrême droite ».",
         X("GabrielAttal", "2126785337741750749"), F, "france"),
        ("Marine Le Pen propose un changement de régime.",
         "2026-11-28",
         "Message sur X (@GabrielAttal), 28 novembre 2026, 22:10, heure de Paris. Il ajoute : « Quand elle s'attaque aux associations. Quand elle s'attaque à la liberté de la presse. Elle veut nous rapprocher de la Hongrie sous Viktor Orbán. » C'est son jugement.",
         X("GabrielAttal", "2126785895819051193"), F, "france"),
    ])

    # --- Gaza ---
    add("jean-noel-barrot", [
        ("Avec 7 pays, la France exhorte l'Autorité palestinienne à organiser au plus vite les élections législatives qui devaient se tenir aujourd'hui et qui ont été repoussées sans raison valable.",
         "2026-11-28",
         "Message sur X (@jnbarrot), ministre de l'Europe et des Affaires étrangères, 28 novembre 2026, 18:18, heure de Paris. Il ajoute qu'« il est urgent de redonner la parole au peuple palestinien ».",
         X("jnbarrot", "2126727416198365535"), G, "gaza"),
    ])

    # --- Pierre-Édouard Stérin : étape ---
    add_step("pierre-edouard-sterin", step("2026-11-28", "Banquet du Canon français à Biarritz",
             "Heurts autour d'un banquet du Canon français, entreprise dont il est actionnaire selon franceinfo ; sept policiers et cinq convives blessés, enquête du parquet de Bayonne.",
             U_FI_BIARRITZ, "franceinfo"))
