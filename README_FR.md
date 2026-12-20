# Analyseur des prix de l'électricité Ontario–Alberta

*Prix des contrats ontariens pour l'éolien, le solaire et le stockage par batteries, et prix horaires du marché albertain*

**Où un nouveau projet éolien, solaire ou de stockage est-il mieux payé : sous contrat en Ontario ou sur le marché ouvert de l'Alberta?**
Ce projet répond avec des données publiques : quatre approvisionnements de la SIERE (47 projets) et 34 319 prix horaires de l'AESO, transformés par une seule commande en constats vérifiés par des tests.
Il en résulte un tableau de bord interactif, un classeur Excel, un rapport Power BI et ce document, en français et en anglais.

**[Ouvrir le tableau de bord interactif](https://surajsonule.github.io/ontario-alberta-power-price-analyzer/)** (en anglais, rien à installer) · [Classeur Excel](outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx) · [Rapport Power BI](#rapport-power-bi) · [Exécution](#8-exécution) · *[English version](README.md)*

Données à jour en décembre 2026 : résultats de la SIERE publiés d'avril à juillet 2026;
prix horaires de l'AESO de janvier 2023 à novembre 2026.

> Les graphiques sont en anglais. Les nombres suivent ici la notation française
> (1 955,1 MW; 88,84 $/MWh).

---

## Principaux constats

![Prix mensuel moyen du pool en Alberta et prix des contrats LT2 de l'Ontario](outputs/charts/png/04_aeso_monthly_price.png)

1. **Le prix du marché en Alberta est passé de bien au-dessus à bien au-dessous du prix d'un
   contrat en Ontario.** Il était en moyenne de 133,63 $/MWh en 2023 et de 33,84 $ en 2026
   (janvier à novembre). Les contrats d'énergie LT2 de l'Ontario sont en moyenne à 88,84 $, et
   la moyenne mensuelle de l'Alberta est inférieure à ce prix chaque mois depuis février 2024
   (au plus près : 88,62 $ en juillet 2024).
   *Conséquence :* à ces prix, un nouveau projet éolien ou solaire en Alberta a besoin d'un
   contrat d'achat d'électricité ou d'autres revenus pour égaler un contrat LT2. En Ontario, le
   risque est de remporter le contrat, puis de construire en respectant le budget.
2. **La prime du soir en Alberta a augmenté en proportion, mais l'écart quotidien qu'une
   batterie peut exploiter a baissé de 71 %.** Les prix du soir sont passés de 1,7 à 2,0 fois la
   moyenne. Mais l'écart entre les quatre heures les plus chères et les quatre heures les moins
   chères d'une journée est passé de 1 246 $ à 357 $ par MW. Les meilleurs 10 % des jours en
   concentrent maintenant 57 %, contre 26 % en 2023.
   *Conséquence :* une batterie qui vit des variations quotidiennes de prix dépend maintenant
   d'environ 33 jours par année.
3. **La demande n'explique pas la baisse des prix en Alberta : à demande égale, les prix sont
   inférieurs de 83 %.** Aux heures où la demande est la même, la moyenne est passée de
   148,40 $/MWh en 2023 à 25,46 $ en 2026.
   *Conséquence :* ne pas compter sur la seule croissance de la demande pour faire remonter les
   prix. C'est l'offre qu'il faut surveiller.
4. **En été, les heures de la mi-journée, où le solaire produit le plus, sont passées du plein
   prix à un rabais de 40 %.** D'avril à septembre, elles valaient 1,03 fois le prix moyen en 2023
   et 0,60 fois en 2026, année où 14 % d'entre elles ont rapporté 0 $.
   *Conséquence :* évaluer un projet solaire en Alberta selon les prix de la mi-journée, et non
   selon le prix moyen.
5. **Une seule offre basse fait baisser la moyenne du volet énergie de LT2; la plupart des
   projets retenus ont un prix plus élevé.** Dunns Valley Solar (200 MW) a été retenu à
   71,74 $/MWh. Sans ce projet, la moyenne passe de 88,84 $ à 92,12 $. Des 13 projets dont le prix
   est publié, 10 sont au-dessus de la moyenne.
   *Conséquence :* comparer une offre pour la fenêtre 2 à des projets de même taille. Les projets
   solaires de 100 MW ou plus sont en moyenne à 82,97 $, et les plus petits à 96,00 $.

**Comment lire ces chiffres :** le prix ontarien s'applique à partir de mai 2030 environ, date à
laquelle la SIERE prévoit la mise en service des projets. La comparaison montre donc les signaux
d'aujourd'hui et n'est pas une prévision. La moyenne de 133,63 $ porte sur toute l'année 2023 (janvier à
novembre 2023 : 141,20 $); les variations en pourcentage comparent les mêmes mois des deux années.
L'écart exploitable par une batterie est un maximum (un cycle par jour, prix connus d'avance, aucune
perte). Les heures de la mi-journée remplacent la production solaire, car ce projet n'a pas de
données de production. Détails dans les [limites](#5-limites).

### Ce que ce contraste signifie pour un promoteur

| | Ontario : remporter un contrat | Alberta : vendre sur le marché |
|---|---|---|
| Mode de rémunération | Contrat de 20 ans, à un prix fixé par une demande de propositions concurrentielle | Prix horaire du pool, de 0 $ à 1 000 $/MWh |
| Prix de l'énergie | **88,84 $/MWh** (moyenne LT2e-1, 2026) | **33,84 $/MWh** (2026, janvier à novembre), contre 133,63 $ en 2023 |
| Stockage par batteries | 563,48 $/MW-jour ouvrable, soit au plus 402 $ par jour civil | Écart quotidien d'au plus 357 $ par MW avec 4 heures de stockage, 465 $ avec 8 heures |
| Où se trouve le risque | Battre les autres offres, puis respecter le budget de construction | Le niveau des prix, le rabais de la mi-journée et quelques très bons jours |
| À surveiller | La cible de la fenêtre 2 et les prix des projets de même taille | La nouvelle offre, la refonte du marché et la croissance de la demande |

Les chiffres sur le stockage donnent seulement un ordre de grandeur. Les obligations
contractuelles, les revenus de la réserve d'exploitation et le coût des batteries ne sont pas dans
ces données.

---

## 1. Ontario : approvisionnements à long terme de la SIERE

La SIERE (Société indépendante d'exploitation du réseau d'électricité, ou IESO) achète de
nouvelles sources d'approvisionnement par des demandes de propositions (DP, ou *RFP* en
anglais) concurrentielles et offre des contrats à long terme :
- **Volet énergie** (LT2e) : les prix des contrats sont en **$/MWh**.
- **Volet capacité** (LT2c, LT1, E-LT1) : les ressources disponibles aux heures de pointe
  sont payées en **$/MW-jour ouvrable**.

Ces deux unités ne doivent jamais être comparées ni moyennées ensemble. Ce projet les garde
séparées partout.

### Fenêtre 1 de LT2 : les projets retenus

La fenêtre 1 de LT2 a retenu **1 955 MW** : 915 MW de solaire (47 %), 640 MW de stockage par
batteries et 400 MW d'éolien. Un projet d'énergie n'a pas signé son contrat. Le volet énergie a donc
obtenu **2,37 TWh sous contrat pour une cible de 3,0 TWh**. La SIERE ajoutera l'écart à la fenêtre 2.

![Capacité contractuelle LT2 fenêtre 1 par technologie](outputs/charts/png/01_lt2_mw_by_technology.png)

| Volet | Projets | Capacité contractuelle | Production prévue | Prix moyen pondéré |
|---|---:|---:|---:|---:|
| LT2e-1 Énergie, tous les projets retenus (avril 2026) | 14 | 1 315,1 MW | 3,02 TWh/an | 87,80 $/MWh (synthèse de la SIERE) |
| LT2e-1 Énergie, tableau final des prix (mai 2026) | 13 | 1 115,1 MW | 2,37 TWh/an | **88,84 $/MWh** |
| LT2c-1 Capacité (juillet 2026) | 3 (tous du stockage par batteries) | 640,0 MW | s.o. | **563,48 $/MW-jour ouvrable** |

**Pourquoi deux lignes pour l'énergie?**
- Les résultats d'avril 2026 de la SIERE comptaient 14 projets. Le tableau de mai 2026 avec
  les prix en compte 13 : le **projet éolien Gichigami** (200 MW) n'y figure pas.
- En juillet 2026, la SIERE a indiqué qu'un promoteur retenu « did not execute their awarded
  Contract » (n'a pas signé le contrat attribué). La cible d'énergie a donc été manquée
  d'environ 628 GWh.
- La SIERE ne nomme pas le projet. Gichigami est le seul projet absent, et les chiffres
  concordent (cible de 3,0 TWh − 2,37 TWh sous contrat = 0,63 TWh). Il s'agit donc très
  probablement de Gichigami.

Les 17 projets LT2 retenus ont tous une participation autochtone d'au moins 50 %. Dix des 14
projets d'énergie sont situés dans le Nord de l'Ontario (zones Nord-Ouest et Nord-Est de la
SIERE).

### Prix des contrats LT2e-1

![Prix contractuel par projet LT2e-1](outputs/charts/png/02_lt2e1_project_prices.png)

- La SIERE pondère la moyenne du volet énergie par la production annuelle prévue (MWh). Nous
  reproduisons exactement ses moyennes publiées (88,84 $ au total, 86,71 $ pour le solaire,
  94,95 $ pour l'éolien).
- Selon la SIERE, le prix moyen pondéré de la fenêtre 1 (87,80 $/MWh, chiffre d'avril) est
  **inférieur de 21 % à celui du *Large Renewable Procurement* (LRP) de 2016** et **de 73 %
  à celui du programme de tarifs de rachat garantis (TRG)** pour l'éolien et le solaire.
- **Un projet influence la moyenne plus que les autres.** Sans Dunns Valley Solar, la moyenne est de
  92,12 $/MWh. Le deuxième effet en importance est celui de Northern Breeze Wind, le seul projet
  éolien dont le prix est publié : sans lui, la moyenne est de 86,71 $. Le prix médian est de 94,50 $.
- **La taille compte.** Les quatre projets solaires de 100 MW ou plus sont en moyenne à 82,97 $/MWh
  (87,89 $ sans Dunns Valley). Les huit plus petits sont en moyenne à 96,00 $.

### Le stockage par batteries dans trois approvisionnements

![Prix de la capacité de stockage par batteries](outputs/charts/png/03_storage_capacity_prices.png)

- Les prix de capacité du stockage par batteries, pondérés par les MW contractuels, ont
  baissé de E-LT1 (2023) à LT1, puis à LT2c-1 (2026).
- Nos chiffres reproduisent l'affirmation de la SIERE : le prix des batteries de LT2c-1 est
  inférieur de 36 % à celui de E-LT1 et de 16 % à celui de LT1.
- **La baisse ne vient pas seulement de projets plus gros.** Les grands projets obtiennent des prix
  plus bas, et les projets ont grossi. Mais pour les seuls projets de 100 MW ou plus, le prix a quand
  même baissé de 33 % :

| Prix du stockage, $/MW-jour ouvrable | E-LT1 (2023) | LT1 | LT2c-1 (2026) | Variation |
|---|---:|---:|---:|---:|
| Tous les projets de stockage | 881,09 $ | 672,32 $ | 563,48 $ | −36 % |
| Projets de 100 MW ou plus | 840,52 $ | 658,84 $ | 563,48 $ | −33 % |

- Chaque demande de propositions a ses propres modalités contractuelles et règles. Il s'agit donc
  d'une tendance des offres retenues, et non d'un indice de coûts comparable.

### Qui remporte les contrats, et vers quoi se dirige la prochaine fenêtre

| Part des MW contractuels | E-LT1 (2023) | LT1 | LT2e-1 (énergie) | LT2c-1 (capacité) |
|---|---:|---:|---:|---:|
| Participation autochtone d'au moins 50 % | 34 % | 64 % | 100 % | 100 % |
| Nord de l'Ontario (zones Nord-Ouest et Nord-Est) | 0 % | 0 % | 95 % | 30 % |
| Gaz | 25 % | 19 % | 0 % | 0 % |
| *Projet de stockage médian* | *19 MW* | *175 MW* | *s.o.* | *190 MW* |

- **Un partenariat autochtone à 50 % est maintenant la norme parmi les projets retenus.** Des 35 projets
  en partenariat, 24 sont à exactement 50 % et aucun ne dépasse 51 %. Un promoteur devrait conclure
  son partenariat bien avant la clôture de la demande de propositions. La SIERE ne publie pas les
  offres perdantes : les données ne montrent donc pas à quel point la participation a aidé une offre.
- **Le volet énergie s'est déplacé vers le Nord :** 95 % de ses MW sont dans les zones Nord-Ouest et
  Nord-Est.
- **Neoen est le seul nom de promoteur retenu dans trois des quatre approvisionnements** (LT1, LT2e-1
  et LT2c-1, 620 MW). CarbonFree a la plus grande part du volet énergie (3 projets, 29 % des MW). Les
  promoteurs sont regroupés selon les noms publiés par la SIERE : ces parts sont donc des minimums.
- **La fenêtre 2 commence avec un écart à combler.** Les 628 GWh manquants de la fenêtre 1 équivalent à
  environ 327 MW de solaire ou 205 MW d'éolien, selon la production par MW des projets de la fenêtre 1.

---

## 2. Alberta : prix du pool de l'AESO, 2023-2026

L'Alberta a un marché de l'énergie seulement (*energy-only*) : les producteurs reçoivent le
**prix horaire du pool**. Ce prix est plafonné à 1 000 $/MWh, avec un plancher de 0 $/MWh.

| Année | Prix moyen du pool | Variation sur la même période un an plus tôt | Heures à 0 $ | Heures à plus de 500 $ | Demande moyenne |
|---|---:|---:|---:|---:|---:|
| 2023 | 133,63 $/MWh | s.o. | 47 | 606 | 9 851 MW |
| 2024 | 62,78 $/MWh | −53,0 % | 376 | 195 | 10 112 MW |
| 2025 | 43,68 $/MWh | −30,4 % | 713 | 138 | 10 316 MW |
| 2026 (janv.-nov.) | 33,84 $/MWh | −23,3 % (par rapport à janv.-nov. 2025 : 44,11 $) | 927 | 85 | 10 490 MW |

Nos moyennes de 2023 et de 2024 correspondent au cent près aux moyennes annuelles publiées
par l'AESO.

![Heures à 0 $ et à plus de 500 $ par année](outputs/charts/png/05_aeso_price_extremes.png)

![Prix moyen du pool selon l'heure de la journée](outputs/charts/png/06_aeso_hour_of_day.png)

- Chaque année, les prix atteignent un sommet pendant les heures commençant entre 17 h et
  19 h, et sont au plus bas à 3 h.
- Le profil quotidien a gardé sa pointe du soir pendant que le niveau général baissait. En
  termes relatifs, les heures du soir valent plus : 2,0 fois la moyenne en 2026, contre 1,7 fois
  en 2023. En dollars, elles valent moins, comme le montre plus bas la section sur les batteries.

### Pourquoi les prix ont baissé : pas à cause de la demande

![Prix moyen du pool à demande égale, 2023 et 2026](outputs/charts/png/08_same_demand.png)

- La demande moyenne a augmenté chaque année, ce qui devrait faire monter les prix. Pour isoler cet
  effet, ce graphique compare seulement les heures où la demande est la même : le prix de 2026 est
  inférieur de 83 %, et il est plus bas à chaque niveau de demande.
- Le résultat est le même avec des tranches de demande de 100 ou de 500 MW.
- La cause se trouve donc du côté de l'offre : par exemple la nouvelle capacité, le prix du combustible
  ou la façon dont les producteurs offrent leur énergie. Ce projet n'a pas de données sur l'offre et ne
  peut pas préciser la cause.

### Ce qu'une batterie peut tirer des variations quotidiennes de prix

![Écart de prix quotidien moyen par MW, 2023 à 2026](outputs/charts/png/07_battery_spread.png)

| Janvier à novembre | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|
| Écart quotidien avec 4 heures de stockage, par MW | 1 246 $ | 605 $ | 506 $ | 357 $ |
| Écart quotidien avec 8 heures de stockage, par MW | 1 840 $ | 824 $ | 634 $ | 465 $ |
| Part de l'écart de 4 heures obtenue les meilleurs 10 % des jours | 26 % | 46 % | 52 % | 57 % |
| Jours où l'écart de 4 heures est inférieur à 100 $ par MW | 4 % | 17 % | 22 % | 37 % |

- **Un rapport plus élevé ne veut pas dire plus d'argent.** Les heures du soir valaient 103 $/MWh de plus
  que l'heure moyenne en 2023, et 35 $/MWh de plus en 2026 (janvier à novembre des deux années).
- **La valeur se concentre sur moins de jours.** Un projet qui en dépend devrait être testé sur une année
  sans ses meilleurs jours.

### Le rabais de la mi-journée et les heures à 0 $ qui arrivent en blocs

![Prix par heure de la journée par rapport à la moyenne, avril à septembre](outputs/charts/png/09_midday_discount.png)

| | 2023 | 2024 | 2025 | 2026 (janv.-nov.) |
|---|---:|---:|---:|---:|
| Prix de la mi-journée ÷ prix moyen, avril à septembre | 1,03 | 0,78 | 0,64 | 0,60 |
| Heures de la mi-journée à 0 $, avril à septembre | 0,2 % | 5,5 % | 6,2 % | 13,8 % |
| Part des heures à 0 $ dans des blocs de 6 heures ou plus | 13 % | 63 % | 59 % | 60 % |
| Jours avec au moins une heure à 0 $ | 5 % | 20 % | 37 % | 47 % |

- Le bloc le plus long a duré 34 heures en 2026. Une batterie de quatre heures ne peut pas reporter
  l'énergie au-delà.
- La mi-journée (de 10 h à 16 h) remplace la production solaire. Le résultat est le même de 9 h à 17 h et
  de 11 h à 15 h.

![Prix moyen par mois et par heure, 2023 et 2026](outputs/charts/png/10_month_hour_heatmap.png)

- Les heures les plus chères (1 % de l'année) représentaient 7 % de la valeur annuelle en 2023 et 23 % en
  2026 : manquer quelques jours coûte maintenant beaucoup plus cher à un producteur.

---

## 3. Contexte du marché

| Sujet | Situation | Source |
|---|---|---|
| **Programme LT2 de la SIERE** | Plusieurs fenêtres visant au total 14 TWh d'énergie et 1 600 MW de capacité, avec des contrats de 20 ans. Selon la SIERE, la demande de l'Ontario pourrait augmenter jusqu'à 90 % d'ici 2050. | Synthèse de la fenêtre 1 de LT2, SIERE, avril 2026 |
| **Fenêtre 2 de LT2** | Demande de propositions et contrats définitifs prévus au **1er trimestre 2027**, propositions au 2e ou 3e trimestre 2027, attribution des contrats au 1er trimestre 2028, mise en service en 2032. La SIERE qualifie ce calendrier d'« approximate and subject to change » (approximatif et susceptible de changer). Première fenêtre ouverte aux installations rééquipées (*repowering*). Cible préliminaire d'énergie de 1 à 3 TWh, augmentée pour couvrir l'écart de la fenêtre 1. | SIERE, LT2 Window 2 Community Engagement, 8 juillet 2026 |
| **Restructuration du marché albertain (REM)** | Restructured Energy Market de l'AESO : « Mid-2027: Implementation […] begins » (mise en œuvre à partir du milieu de 2027). Ajoute des **prix marginaux localisés** (*locational marginal pricing*, LMP : le prix varie selon l'emplacement) et un marché du jour précédent (*day-ahead*) amélioré pour les réserves d'exploitation. Date de mise en service complète : **à vérifier**. | AESO, aperçu du REM et conception finale (août 2025) |
| **Heure de l'Alberta** | Depuis le 1er novembre 2026, l'Alberta reste à UTC−6 toute l'année (plus de recul de l'heure à l'automne). La chaîne de traitement en tient compte. | Gouvernement de l'Alberta; base IANA tzdata 2026f |
| **CII dans les technologies propres (fédéral)** | Crédit d'impôt à l'investissement remboursable pouvant atteindre **30 %** pour les biens admissibles (dont le solaire, l'éolien et le stockage d'énergie fixe) prêts à être mis en service d'ici la fin de 2033. Taux réduit de 10 points si les exigences relatives à la main-d'œuvre ne sont pas respectées. | Agence du revenu du Canada |
| **CII dans l'électricité propre (fédéral)** | Crédit remboursable pouvant atteindre **15 %** du coût en capital des biens d'électricité propre admissibles. Offert depuis que le **projet de loi C-15 a reçu la sanction royale le 26 mars 2026**. | Agence du revenu du Canada |

Les références complètes (adresses et dates de consultation) sont dans
[data/SOURCES.md](data/SOURCES.md) (en anglais).

---

## 4. Données et méthode

### Sources
- **Résultats de la SIERE** (6 PDF) : LT2e-1 d'avril et de mai 2026, LT2c-1 de juillet 2026,
  la synthèse de la fenêtre 1 de LT2, le tableau des résultats de LT1 et les résultats de
  E-LT1 (2023).
- **AESO**, rapport *Historical Pool Price* du système d'échange d'énergie (*Energy Trading System*, ETS) : 34 319 prix horaires
  et la charge interne de l'Alberta (demande), de janvier 2023 à novembre 2026.

Les fichiers bruts sont conservés dans Git (`data/raw/`) et ne sont jamais modifiés. Chaque
fichier est répertorié dans [data/SOURCES.md](data/SOURCES.md).

### Chaîne de traitement

```
00_download_data.py   télécharge les fichiers bruts (ignore ceux déjà présents)
01_extract_ieso.py    extrait les tableaux des PDF de la SIERE
02_clean_ieso.py      nettoie, normalise et combine les projets de la SIERE
03_clean_aeso.py      construit une série horaire complète, puis les tableaux mensuels et annuels
03a_validate_data.py  15 contrôles qui arrêtent la reconstruction avant qu'une erreur se propage
03b_analyze_market.py l'analyse : tableaux, principaux constats et leurs limites
04_build_excel.py     classeur Excel avec formules actives
05_build_charts.py    graphiques PNG et HTML interactifs
06_prepare_powerbi.py schéma en étoile Power BI, thème et valeurs attendues
07_build_powerbi_report.py  rapport Power BI sous forme de projet (PBIP) : modèle, mesures DAX, 3 pages
08_build_duckdb.py    base de données DuckDB et requêtes d'analyse SQL
09_build_dashboard.py tableau de bord Web (docs/index.html), publié avec GitHub Pages
```

### Points délicats
- **Tableaux PDF sans lignes verticales.** Les PDF de la SIERE ne tracent que des lignes
  horizontales, et la détection standard de tableaux ne trouve donc rien. Le script déduit
  les bords des colonnes à partir des segments de ces lignes et reconstruit chaque tableau
  (`01_extract_ieso.py`).
- **Deux unités de prix et deux méthodes de pondération.**
  - Les moyennes du volet énergie sont pondérées par les MWh prévus.
  - Les moyennes du volet capacité sont pondérées par les MW contractuels. Pour E-LT1, on
    utilise la plus élevée des capacités d'été et d'hiver : seule la capacité d'hiver
    reproduit la moyenne de 1 093,22 $ des centrales au gaz publiée par la SIERE.
  - Le classeur Excel et la mesure Power BI refusent de faire une moyenne entre unités.
- **L'heure en Alberta.** L'AESO identifie les heures par leur « heure de fin » (hour
  ending) en heure locale :
  - Au printemps, l'heure HE02 n'existe pas.
  - À l'automne, l'heure répétée est notée « 02* ».
  - Depuis novembre 2026, il n'y a plus de changement d'heure à l'automne.
  - La chaîne de traitement convertit chaque étiquette en horodatage exact et garde l'UTC
    comme clé unique. Des tests vérifient chaque jour de changement d'heure.
- **Des constats qui se vérifient eux-mêmes.** Chaque phrase des principaux constats est liée à une
  condition sur les données. Si de nouvelles données ne l'appuient plus, la reconstruction s'arrête au
  lieu de la publier. Les tests recalculent les chiffres clés en SQL et refont l'analyse avec d'autres
  choix.
- **Des choix séparés du code.** Les heures, les seuils et les limites de validation sont dans
  [config.toml](config.toml).
- **Ne jamais inventer de données.** Les heures manquantes restent vides et ne sont jamais
  remplies. Les faits incertains sont marqués « à vérifier ». Un chiffre dérivé (par
  exemple, un prix recalculé) est présenté comme une estimation et n'est pas enregistré dans
  les données.

### Validation : chiffres publiés reproduits exactement

| Vérification | Notre résultat | Chiffre publié |
|---|---|---|
| Totaux LT2e-1, avril (14 projets) | 1 315,10 MW; 3 020 156,91 MWh | Identique (synthèse de la SIERE) |
| Prix moyen pondéré LT2e-1, mai (13 projets) | 88,84 $/MWh (solaire 86,71 $, éolien 94,95 $) | Identique (tableau de la SIERE) |
| Prix moyen pondéré LT2c-1 | 563,48 $/MW-jour ouvrable | Identique |
| Prix moyen pondéré du stockage LT1 | 672,32 $/MW-jour ouvrable | Identique |
| Prix moyens pondérés E-LT1, stockage et gaz | 881,09 $ et 1 093,22 $/MW-jour ouvrable | Identique |
| Prix du stockage LT2c-1 par rapport à E-LT1 et à LT1 | Inférieur de 36 % et de 16 % | SIERE : inférieur de 36 % et de 16 % |
| Prix moyen annuel du pool AESO, 2023 et 2024 | 133,63 $ et 62,78 $/MWh | Identique (AESO, 2024 Annual Market Statistics) |

Ces vérifications sont automatisées : **206 tests `pytest`** couvrent l'extraction, le
nettoyage, le traitement de l'heure, l'analyse, les formules Excel, les graphiques, le tableau de
bord, les tables Power BI et le rapport Power BI. Un contrôle distinct (`03a_validate_data.py`)
s'exécute à chaque reconstruction et produit
[VALIDATION_REPORT.md](data/processed/VALIDATION_REPORT.md) (en anglais).

### Rapport Power BI

Le rapport est écrit sous forme de code par `07_build_powerbi_report.py`, en tant que projet
Power BI (PBIP) : le modèle de données en TMDL et les pages en PBIR, deux formats texte. Il a
été ouvert dans Power BI Desktop (novembre 2026) et chaque mesure a été comparée à
[EXPECTED_VALUES.md](powerbi/EXPECTED_VALUES.md) : toutes les valeurs concordent.

| Approvisionnements en Ontario (LT2e-1 sélectionné) | Prix du stockage par batteries | Prix du pool en Alberta (2026 sélectionnée) |
|---|---|---|
| ![Page des approvisionnements en Ontario](powerbi/screenshots/page1.png) | ![Page du stockage par batteries](powerbi/screenshots/page2.png) | ![Page du prix du pool en Alberta](powerbi/screenshots/page3.png) |

Pour l'ouvrir : [powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip](powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip)
→ **Accueil → Actualiser** (*Home → Refresh*; les données sont chargées depuis ce dépôt
GitHub). Détails dans [POWER_BI_GUIDE.md](powerbi/POWER_BI_GUIDE.md) (en anglais).

### Analyse SQL (DuckDB)

`08_build_duckdb.py` charge aussi les tables traitées dans une base de données DuckDB (`data/tracker.duckdb`, une base SQL contenue dans un seul fichier, reconstruite à chaque exécution). Cinq questions sur le marché reçoivent une réponse en SQL. Chaque requête est dans [sql/](sql/) et son résultat dans [sql/results/](sql/results/); des tests comparent chaque résultat aux chiffres validés ci-dessus.

**1. Quel est le prix contractuel moyen pondéré de chaque approvisionnement, par technologie?** Dans chaque approvisionnement, le solaire coûte moins cher que l'éolien (LT2e-1) et le stockage par batteries moins cher que le gaz (E-LT1 et LT1).

<details><summary>Requête (<code>sql/q1_weighted_price_by_technology.sql</code>)</summary>

```sql
-- Question: what is the weighted average contract price in each procurement, by technology?
-- IESO weights energy prices ($/MWh) by expected annual production (MWh) and capacity
-- prices ($/MW-business day) by contract capacity (MW). The two units are never mixed.
-- Projects without a price (Gichigami Wind, absent from the LT2e-1 price table) are left out.
SELECT
    procurement,
    technology,
    price_unit,
    COUNT(*) AS projects,
    CASE WHEN price_unit = '$/MWh' THEN 'expected MWh' ELSE 'contract MW' END AS weighted_by,
    ROUND(SUM(price * price_weight) / SUM(price_weight), 2) AS weighted_avg_price
FROM (
    SELECT
        *,
        CASE
            WHEN price_unit = '$/MWh' THEN expected_annual_production_mwh
            ELSE contract_capacity_mw
        END AS price_weight
    FROM ieso_projects
    WHERE price IS NOT NULL
)
GROUP BY procurement, round_order, technology, price_unit
ORDER BY round_order, technology;
```

</details>

| Approvisionnement | Technologie | Unité de prix | Projets | Pondéré par | Prix moyen pondéré |
|---|---|---|---|---|---|
| E-LT1 | Stockage par batteries | $/MW-jour ouvrable | 15 | MW contractuels | 881,09 |
| E-LT1 | Gaz | $/MW-jour ouvrable | 2 | MW contractuels | 1 093,22 |
| LT1 | Stockage par batteries | $/MW-jour ouvrable | 10 | MW contractuels | 672,32 |
| LT1 | Gaz | $/MW-jour ouvrable | 2 | MW contractuels | 1 679,52 |
| LT1 | Autre | $/MW-jour ouvrable | 1 | MW contractuels | 2 380,0 |
| LT2e-1 | Solaire | $/MWh | 12 | MWh prévus | 86,71 |
| LT2e-1 | Éolien | $/MWh | 1 | MWh prévus | 94,95 |
| LT2c-1 | Stockage par batteries | $/MW-jour ouvrable | 3 | MW contractuels | 563,48 |

**2. Comment le prix de la capacité de stockage par batteries a-t-il évolué d'un approvisionnement à l'autre?** Chaque approvisionnement a été moins cher que le précédent : −23,7 % de E-LT1 à LT1, puis −16,2 % jusqu'à LT2c-1, soit −36,0 % au total.

<details><summary>Requête (<code>sql/q2_storage_price_trend.sql</code>)</summary>

```sql
-- Question: how has the price of battery storage capacity changed from one procurement to the next?
-- Prices are in $/MW-business day, weighted by contract capacity (MW), as IESO does.
WITH by_round AS (
    SELECT
        procurement,
        round_order,
        COUNT(*) AS projects,
        SUM(contract_capacity_mw) AS contract_mw,
        SUM(price * contract_capacity_mw) / SUM(contract_capacity_mw) AS avg_price
    FROM ieso_projects
    WHERE technology = 'Battery Storage' AND price IS NOT NULL
    GROUP BY procurement, round_order
)
SELECT
    procurement,
    projects,
    ROUND(contract_mw, 1) AS contract_mw,
    ROUND(avg_price, 2) AS weighted_avg_price,
    ROUND(100 * (avg_price / LAG(avg_price) OVER (ORDER BY round_order) - 1), 1)
        AS change_vs_previous_round_pct,
    ROUND(100 * (avg_price / FIRST_VALUE(avg_price) OVER (ORDER BY round_order) - 1), 1)
        AS change_vs_e_lt1_pct
FROM by_round
ORDER BY round_order;
```

</details>

| Approvisionnement | Projets | MW contractuels | Prix moyen pondéré ($/MW-jour ouvrable) | Variation par rapport au précédent (%) | Variation par rapport à E-LT1 (%) |
|---|---|---|---|---|---|
| E-LT1 | 15 | 881,7 | 881,09 | s.o. | 0,0 |
| LT1 | 10 | 1 784,2 | 672,32 | −23,7 | −23,7 |
| LT2c-1 | 3 | 640,0 | 563,48 | −16,2 | −36,0 |

**3. Combien d'heures par année le prix du pool en Alberta est-il à 0 $, ou au-dessus de 500 $/MWh?** Les heures à 0 $ sont passées de 0,5 % à 11,6 % de l'année, et les heures à plus de 500 $ de 6,9 % à 1,1 %.

<details><summary>Requête (<code>sql/q3_extreme_price_hours.sql</code>)</summary>

```sql
-- Question: how many hours a year does Alberta's pool price sit at $0, or rise above $500/MWh?
-- The price floor is $0/MWh, so "at $0" means a price of $0 or less. 2026 covers January to November.
SELECT
    YEAR(date) AS year,
    STRFTIME(MIN(date), '%b') || '–' || STRFTIME(MAX(date), '%b') AS months,
    COUNT(*) AS hours,
    COUNT(*) FILTER (WHERE pool_price_cad_mwh <= 0) AS hours_at_0,
    ROUND(100 * COUNT(*) FILTER (WHERE pool_price_cad_mwh <= 0) / COUNT(*), 1) AS share_at_0_pct,
    COUNT(*) FILTER (WHERE pool_price_cad_mwh > 500) AS hours_above_500,
    ROUND(100 * COUNT(*) FILTER (WHERE pool_price_cad_mwh > 500) / COUNT(*), 1)
        AS share_above_500_pct
FROM aeso_hourly
GROUP BY YEAR(date)
ORDER BY year;
```

</details>

| Année | Mois | Heures | Heures à 0 $ | Part à 0 $ (%) | Heures à plus de 500 $ | Part à plus de 500 $ (%) |
|---|---|---|---|---|---|---|
| 2023 | janv.–déc. | 8 760 | 47 | 0,5 | 606 | 6,9 |
| 2024 | janv.–déc. | 8 784 | 376 | 4,3 | 195 | 2,2 |
| 2025 | janv.–déc. | 8 760 | 713 | 8,1 | 138 | 1,6 |
| 2026 | janv.–nov. | 8 015 | 927 | 11,6 | 85 | 1,1 |

**4. Combien les heures du soir valent-elles de plus que l'heure moyenne, et l'écart change-t-il?** Les heures du soir (commençant entre 17 h et 20 h) ont valu de 1,7 à 2,1 fois l'heure moyenne. L'heure la plus chère est passée de 17 h à 19 h, et 3 h a toujours été la moins chère.

<details><summary>Requête (<code>sql/q4_evening_premium.sql</code>)</summary>

```sql
-- Question: how much more are evening hours worth than the average hour, and is the gap changing?
-- Evening = hours beginning 17:00 to 20:00, Alberta time. The hour is read from the local
-- timestamp (for example "2023-01-01 17:00:00-07:00" -> 17).
WITH hourly AS (
    SELECT
        YEAR(date) AS year,
        CAST(SUBSTR(datetime, 12, 2) AS INTEGER) AS hour_beginning,
        pool_price_cad_mwh AS price
    FROM aeso_hourly
),
by_hour AS (
    SELECT year, hour_beginning, AVG(price) AS avg_price
    FROM hourly
    GROUP BY year, hour_beginning
)
SELECT
    h.year,
    ROUND(AVG(h.price), 2) AS avg_price,
    ROUND(AVG(h.price) FILTER (WHERE h.hour_beginning BETWEEN 17 AND 20), 2) AS evening_avg_price,
    ROUND(AVG(h.price) FILTER (WHERE h.hour_beginning BETWEEN 17 AND 20) / AVG(h.price), 1)
        AS evening_to_average_ratio,
    (SELECT ARG_MAX(b.hour_beginning, b.avg_price) FROM by_hour b WHERE b.year = h.year)
        AS most_expensive_hour,
    (SELECT ARG_MIN(b.hour_beginning, b.avg_price) FROM by_hour b WHERE b.year = h.year)
        AS cheapest_hour
FROM hourly h
GROUP BY h.year
ORDER BY h.year;
```

</details>

| Année | Prix moyen ($/MWh) | Prix moyen du soir ($/MWh) | Soir ÷ moyenne | Heure la plus chère (début) | Heure la moins chère (début) |
|---|---|---|---|---|---|
| 2023 | 133,63 | 228,89 | 1,7 | 17 | 3 |
| 2024 | 62,78 | 112,37 | 1,8 | 18 | 3 |
| 2025 | 43,68 | 92,32 | 2,1 | 19 | 3 |
| 2026 | 33,84 | 68,71 | 2,0 | 19 | 3 |

**5. Le prix du pool en Alberta a-t-il baissé pendant que la demande augmentait?** Oui. Le prix moyen a baissé chaque année (−53,0 %, −30,4 %, −23,3 %), alors que la demande moyenne a augmenté de 2,0 % à 2,8 % par année.

<details><summary>Requête (<code>sql/q5_price_vs_demand.sql</code>)</summary>

```sql
-- Question: did Alberta's pool price fall while demand grew?
-- Each year is compared with the same months of the year before, so 2026 (January to
-- November) is compared with January to November 2025, not with the whole of 2025.
WITH hourly AS (
    SELECT
        YEAR(date) AS year,
        MONTH(date) AS month,
        pool_price_cad_mwh AS price,
        ail_demand_mw AS demand
    FROM aeso_hourly
),
yearly AS (
    SELECT year, MAX(month) AS last_month, AVG(price) AS avg_price, AVG(demand) AS avg_demand
    FROM hourly
    GROUP BY year
),
year_before AS (
    -- the previous year, cut to the months the current year covers
    SELECT y.year, AVG(h.price) AS avg_price, AVG(h.demand) AS avg_demand
    FROM yearly y
    JOIN hourly h ON h.year = y.year - 1 AND h.month <= y.last_month
    GROUP BY y.year
)
SELECT
    y.year,
    ROUND(y.avg_price, 2) AS avg_price,
    ROUND(b.avg_price, 2) AS same_months_year_before_price,
    ROUND(100 * (y.avg_price / b.avg_price - 1), 1) AS price_change_pct,
    CAST(ROUND(y.avg_demand) AS INTEGER) AS avg_demand_mw,
    ROUND(100 * (y.avg_demand / b.avg_demand - 1), 1) AS demand_change_pct
FROM yearly y
LEFT JOIN year_before b USING (year)
ORDER BY y.year;
```

</details>

| Année | Prix moyen ($/MWh) | Mêmes mois, année précédente ($/MWh) | Variation du prix (%) | Demande moyenne (MW) | Variation de la demande (%) |
|---|---|---|---|---|---|
| 2023 | 133,63 | s.o. | s.o. | 9 851 | s.o. |
| 2024 | 62,78 | 133,63 | −53,0 | 10 112 | 2,7 |
| 2025 | 43,68 | 62,78 | −30,4 | 10 316 | 2,0 |
| 2026 | 33,84 | 44,11 | −23,3 | 10 490 | 2,8 |

---

## 5. Limites

- **Les deux prix s'appliquent à des années différentes.** La SIERE prévoit la mise en service des
  projets LT2e-1 à partir de mai 2030, avec des contrats de 20 ans. Les prix de l'Alberta sont ceux de
  2023 à 2026. Ces données ne permettent pas de connaître le prix de 2030 en Alberta. Les prix ne sont
  pas corrigés de l'inflation.
- **Pas de données de production, donc pas de prix capté.** Le prix de la mi-journée remplace ce que
  gagne le solaire. Un vrai prix capté par le solaire ou l'éolien exige la production horaire par type
  de combustible.
- **L'écart exploitable par une batterie est un maximum.** Il suppose un cycle par jour, des prix connus
  d'avance et aucune perte, et il exclut les revenus de la réserve d'exploitation. Le montant ontarien
  par jour civil compte chaque jour de semaine comme un jour ouvrable : c'est aussi un maximum.
- **Seuls les projets retenus sont visibles.** La SIERE ne publie pas les offres perdantes : les données
  ne montrent donc pas de taux de réussite. LT2e-1 compte 13 prix, un petit échantillon.
- **Éolien Gichigami :** « très probablement » le projet qui n'a pas signé. C'est notre
  déduction; la SIERE ne le nomme pas.
- **Technologie de stockage :** les tableaux de stockage de la SIERE ne précisent pas la
  technologie. Tous les projets de stockage sont classés comme stockage par batteries; pour
  trois projets E-LT1 dont le nom ne l'indique pas, il s'agit d'une hypothèse (à vérifier).
- **2026 est une année partielle** (janvier à novembre). Les comparaisons d'une année sur
  l'autre pour 2026 utilisent les mêmes mois de 2025.
- **Contrats différents :** les prix de différentes demandes de propositions reflètent des modalités
  contractuelles différentes. Il faut donc les comparer avec prudence.
- **Aucune prévision :** ce projet décrit des résultats publiés et des prix passés. Il ne
  prévoit pas les prix et ne modélise pas les revenus des projets.

---

## 6. Feuille de route

L'analyseur couvre deux marchés à partir de fichiers publiés, mis à jour manuellement. Les
prochaines étapes rendent les données plus fraîches, expliquent les tendances de prix au
lieu de seulement les décrire et élargissent la couverture à d'autres provinces.

**Des données plus fraîches**
- **Mise à jour mensuelle automatique :** un flux de travail GitHub Actions planifié
  télécharge les derniers prix de l'AESO, reconstruit tous les livrables et exécute les
  tests. L'analyseur reste à jour, et une vérification qui échoue empêche la publication
  d'une mise à jour erronée.
- **Données de l'AESO en direct par son API :** lire les prix dans l'API publique de
  l'AESO plutôt que dans le rapport historique supprime l'étape de téléchargement et
  permet des mises à jour plus fréquentes que mensuelles.
- **Application à mise à jour sur demande :** une petite application obtient les derniers
  prix de l'AESO lorsque l'utilisateur le demande et met les graphiques à jour, sans
  exécuter la chaîne de traitement localement.

**Une analyse plus poussée**
- **Données sur l'offre :** la production de l'AESO par type de combustible et sa liste
  des projets de raccordement montrent la puissance éolienne, solaire et de stockage déjà
  mise en service et celle qui attend encore son raccordement. Elles vérifient dans quelle
  mesure la nouvelle offre explique la baisse des prix du pool en Alberta.

**Une couverture élargie**
- **Approvisionnements d'Hydro-Québec et de BC Hydro :** ajouter leurs appels d'offres
  permet les mêmes comparaisons de prix et de technologies entre l'Ontario, le Québec et
  la Colombie-Britannique.
- **Carte de l'emplacement des projets retenus :** situer chaque projet par municipalité
  et par zone montre où la nouvelle capacité se construit et comment elle se répartit
  entre les zones électriques de l'Ontario.

---

## 7. Livrables

| Livrable | Emplacement | Ouvrir avec |
|---|---|---|
| Données propres | [data/processed/](data/processed/) (`ieso_lt2_projects.csv`, `ieso_lt1_elt1_projects.csv`, `aeso_pool_price_*.csv`) | Excel, tout outil CSV |
| Rapports sur la qualité des données | [DATA_QUALITY_IESO.md](data/processed/DATA_QUALITY_IESO.md), [DATA_QUALITY_AESO.md](data/processed/DATA_QUALITY_AESO.md) (en anglais) | Visionneuse Markdown |
| Analyse | [data/processed/analysis/](data/processed/analysis/) : 13 tableaux et `key_findings.json` (texte et chiffres, en anglais) | Excel, tout outil CSV |
| Classeur Excel | [outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx](outputs/excel/Ontario_Alberta_Power_Price_Analyzer.xlsx) : principaux constats, synthèse, tableaux des projets, tableau croisé par technologie, AESO mensuel, sources | Excel |
| Graphiques | [outputs/charts/png/](outputs/charts/png/) (statiques), [outputs/charts/html/](outputs/charts/html/) (interactifs) | Visionneuse d'images, navigateur |
| Power BI | [Ontario_Alberta_Power_Price_Analyzer.pbip](powerbi/Ontario_Alberta_Power_Price_Analyzer.pbip) : le rapport de 3 pages; [powerbi/tables/](powerbi/tables/) : tables en schéma en étoile; [POWER_BI_GUIDE.md](powerbi/POWER_BI_GUIDE.md) (mesures DAX); [EXPECTED_VALUES.md](powerbi/EXPECTED_VALUES.md); [captures d'écran](powerbi/screenshots/) | Power BI Desktop |
| SQL | [sql/](sql/) : 5 requêtes d'analyse; [sql/results/](sql/results/) : leurs résultats; `data/tracker.duckdb` (construite localement) | DuckDB, tout outil SQL |
| Tableau de bord Web | [docs/index.html](docs/index.html), publié à [l'adresse du tableau de bord](https://surajsonule.github.io/ontario-alberta-power-price-analyzer/) : principaux constats et graphiques filtrables, données intégrées à la page (en anglais) | Tout navigateur |

---

## 8. Exécution

Prérequis : Python 3.11 ou plus récent, et Git. Les commandes s'appliquent à Windows PowerShell.

```powershell
git clone https://github.com/surajsonule/ontario-alberta-power-price-analyzer.git
cd ontario-alberta-power-price-analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python run_all.py      # reconstruit toutes les données traitées et les livrables à partir de data/raw/
pytest                 # exécute les 206 tests de qualité des données
python run_all.py --test   # les deux en une seule étape
```

Les données brutes sont déjà dans le dépôt; aucun téléchargement n'est nécessaire.
`python run_all.py --download` télécharge d'abord tout fichier brut manquant (les fichiers
déjà présents sont ignorés). Notez que `ieso.ca` peut être inaccessible depuis l'extérieur
du Canada.

Une reconstruction à partir des mêmes données produit des fichiers identiques octet pour
octet : `git status` n'affiche donc que les vrais changements.

---

## 9. Structure du projet

```
data/raw/            fichiers originaux, jamais modifiés (ieso/, aeso/)
config.toml          choix d'analyse et limites de validation
data/processed/      CSV propres, rapports sur la qualité des données et tableaux analysis/
data/SOURCES.md      chaque source : adresse, éditeur, date de consultation
scripts/             scripts numérotés de la chaîne de traitement (00 à 09)
notebooks/           carnets Jupyter d'exploration
tests/               tests pytest de qualité des données
outputs/excel/       classeur Excel
outputs/charts/      graphiques PNG et HTML
powerbi/             rapport Power BI (.pbip), tables, thème, guide et captures d'écran
sql/                 requêtes d'analyse SQL (DuckDB) et leurs résultats
docs/                tableau de bord Web (une page, publiée avec GitHub Pages)
run_all.py           reconstruit tout, dans l'ordre
```

Réalisé avec pandas, pdfplumber, openpyxl, matplotlib, plotly et pytest. Le style du code
est vérifié avec Ruff.

---

## 10. Licence et conditions d'utilisation des données

- **Code** (scripts, tests, carnets) : licence MIT, voir [LICENSE](LICENSE).
- **Données** : les fichiers de `data/raw/` et les données qui en sont tirées appartiennent à
  leurs éditeurs et ne sont **pas** visés par la licence MIT. Ils sont reproduits sans
  modification, à des fins non commerciales et éducatives, selon les conditions
  d'utilisation de la SIERE et de l'AESO. Mentions de droit d'auteur exigées :
  [DATA_NOTICE.md](DATA_NOTICE.md) (en anglais).
