import type { Source } from './types';

/**
 * Références citées dans le guide, classées par niveau de preuve, puis par auteur.
 * Chaque fiche renvoie à ses sources par `id`. Référence au format APA 7, DOI quand il existe.
 *
 * Niveau d'une source : A méta-analyse ou revue systématique, B expériences concordantes,
 * C étude isolée, revue narrative ou modèle de terrain, D ouvrage de praticiens.
 * Vérification des références de la fiche « Écouter et vérifier » : recherche/10-sources-fiche-ecouter.md.
 */
export const sources: Source[] = [
  // A
  {
    id: 'frazier-2017',
    texte:
      'Frazier, M. L., Fainshmidt, S., Klinger, R. L., Pezeshkan, A., & Vracheva, V. (2017). Psychological safety: A meta-analytic review and extension. Personnel Psychology, 70(1), 113–165. https://doi.org/10.1111/peps.12183',
    // Lu (recherche/03) : 136 échantillons, plus de 22 000 personnes ; apprentissage 0,62, partage d'information 0,52 ; clarté des rôles 0,63, soutien des pairs 0,62 ; performance subjective 0,40, objective 0,07 ; au niveau individuel, l'interdépendance est le lien le plus fort (0,86).
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1111/peps.12183',
  },
  {
    id: 'kluger-denisi-1996',
    texte:
      'Kluger, A. N., & DeNisi, A. (1996). The effects of feedback interventions on performance: A historical review, a meta-analysis, and a preliminary feedback intervention theory. Psychological Bulletin, 119(2), 254–284. https://doi.org/10.1037/0033-2909.119.2.254',
    // Lu (recherche/03) : 607 effets, 23 663 observations ; effet moyen positif (d = 0,41), mais plus d'un tiers des interventions font baisser la performance ; selon la théorie provisoire des auteurs, l'effet baisse quand l'attention passe de la tâche à soi. Études surtout de laboratoire.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/0033-2909.119.2.254',
  },
  {
    id: 'lu-2012',
    texte:
      'Lu, L., Yuan, Y. C., & McLeod, P. L. (2012). Twenty-five years of hidden profiles in group decision making: A meta-analysis. Personality and Social Psychology Review, 16(1), 54–75. https://doi.org/10.1177/1088868311417243',
    // Résumé lu par PubMed (PMID 21896790) : 65 études, 3 189 groupes ; les groupes citent deux écarts types de plus d'informations communes que d'informations propres à un membre ; avec un profil caché, ils trouvent huit fois moins souvent la solution que les groupes qui ont toute l'information ; études du paradigme du profil caché, donc des tâches expérimentales ; partager l'information propre va avec de meilleures décisions.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1177/1088868311417243',
  },
  {
    id: 'mesmer-magnus-2009',
    texte:
      'Mesmer-Magnus, J. R., & DeChurch, L. A. (2009). Information sharing and team performance: A meta-analysis. Journal of Applied Psychology, 94(2), 535–546. https://doi.org/10.1037/a0013773',
    // Résumé lu par PubMed (PMID 19271807) : 72 études, 4 795 groupes ; le partage d'information prédit la performance, la cohésion et la satisfaction ; une discussion structurée et la coopération le favorisent.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/a0013773',
  },
  {
    id: 'de-wit-2012',
    texte:
      'de Wit, F. R. C., Greer, L. L., & Jehn, K. A. (2012). The paradox of intragroup conflict: A meta-analysis. Journal of Applied Psychology, 97(2), 360–390. https://doi.org/10.1037/a0024844',
    // Résumé lu par PubMed (PMID 21842974) : 116 études, 8 880 groupes ; conflit entre personnes et de fonctionnement liés à de moins bons résultats ; pas de lien négatif fort entre conflit sur la tâche et performance.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/a0024844',
  },
  {
    id: 'rose-2002',
    texte:
      'Rose, S., Bisson, J., Churchill, R., & Wessely, S. (2002). Psychological debriefing for preventing post traumatic stress disorder (PTSD). Cochrane Database of Systematic Reviews, (2), CD000560. https://doi.org/10.1002/14651858.CD000560',
    // Résumé lu par PubMed (PMID 12076399) : une séance unique de débriefing psychologique ne prévient pas le stress post-traumatique.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1002/14651858.CD000560',
  },
  {
    id: 'de-dreu-weingart-2003',
    texte:
      'De Dreu, C. K. W., & Weingart, L. R. (2003). Task versus relationship conflict, team performance, and team member satisfaction: A meta-analysis. Journal of Applied Psychology, 88(4), 741–749. https://doi.org/10.1037/0021-9010.88.4.741',
    // Résumé lu par PubMed (PMID 12940412) : conflits de relation et de tâche liés négativement à la performance et à la satisfaction, contrairement à l'idée qu'un conflit de tâche aide ; moins nuisible quand il reste séparé du conflit de relation.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/0021-9010.88.4.741',
  },
  {
    id: 'mullen-1994',
    texte:
      'Mullen, B., Anthony, T., Salas, E., & Driskell, J. E. (1994). Group cohesiveness and quality of decision making: An integration of tests of the groupthink hypothesis. Small Group Research, 25(2), 189–204. https://doi.org/10.1177/1046496494252003',
    // Résumé lu (recherche/03, via un agrégateur) : la cohésion n'a pas d'effet global sur la qualité de la décision ; elle nuit avec un responsable directif, et quand elle repose sur l'attirance entre membres.
    type: 'meta-analyse',
    niveau: 'B',
    doi: '10.1177/1046496494252003',
  },
  {
    id: 'lee-willis-tian-2018',
    texte:
      'Lee, A., Willis, S., & Tian, A. W. (2018). Empowering leadership: A meta-analytic examination of incremental contribution, mediation, and moderation. Journal of Organizational Behavior, 39(3), 306–325. https://doi.org/10.1002/job.2220',
    // Lu (recherche/03) : 105 échantillons ; un responsable qui donne de l'autonomie va avec plus de performance, d'entraide et de créativité, aux niveaux individuel et de l'équipe, au-delà des autres styles ; la confiance et le sentiment de maîtrise font le lien.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1002/job.2220',
  },
  {
    id: 'hughes-2016',
    texte:
      'Hughes, A. M., Gregory, M. E., Joseph, D. L., Sonesh, S. C., Marlow, S. L., Lacerenza, C. N., Benishek, L. E., King, H. B., & Salas, E. (2016). Saving lives: A meta-analysis of team training in healthcare. Journal of Applied Psychology, 101(9), 1266–1304. https://doi.org/10.1037/apl0000120',
    // Résumé lu par PubMed (PMID 27599089) : la formation au travail d'équipe en santé améliore les réactions, l'apprentissage, le transfert dans la pratique et les résultats (d de 0,37 à 0,89) ; moins efficace quand le programme inclut du retour d'information.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/apl0000120',
  },
  {
    id: 'lundahl-2013',
    texte:
      'Lundahl, B., Moleni, T., Burke, B. L., Butters, R., Tollefson, D., Butler, C., & Rollnick, S. (2013). Motivational interviewing in medical care settings: A systematic review and meta-analysis of randomized controlled trials. Patient Education and Counseling, 93(2), 157–168. https://doi.org/10.1016/j.pec.2013.07.012',
    // Résumé lu par PubMed (PMID 24001658) : 48 essais randomisés, 9 618 personnes, en milieu médical ; avantage modeste de l'entretien motivationnel (rapport de cotes 1,55) ; marche aussi en consultation brève ; peu d'effet sur les troubles alimentaires et certains résultats médicaux.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1016/j.pec.2013.07.012',
  },
  {
    id: 'magill-2018',
    texte:
      'Magill, M., Apodaca, T. R., Borsari, B., Gaume, J., Hoadley, A., Gordon, R. E. F., Tonigan, J. S., & Moyers, T. (2018). A meta-analysis of motivational interviewing process: Technical, relational, and conditional process models of change. Journal of Consulting and Clinical Psychology, 86(2), 140–157. https://doi.org/10.1037/ccp0000250',
    // Résumé lu par PubMed (PMID 29265832) : 36 études, 3 025 personnes ; les gestes conformes à l'entretien motivationnel vont avec plus de discours de changement (r = 0,55), et aussi plus de discours de maintien (r = 0,40) ; les gestes contraires vont avec plus de discours de maintien.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/ccp0000250',
  },
  {
    id: 'pinquart-2017',
    texte:
      'Pinquart, M. (2017). Associations of parenting dimensions and styles with externalizing problems of children and adolescents: An updated meta-analysis. Developmental Psychology, 53(5), 873–932. https://doi.org/10.1037/dev0000295',
    // Résumé lu par PubMed (PMID 28459276) : 1 435 études ; chaleur, cadre, autonomie laissée et style chaleureux et ferme vont avec un peu moins de troubles du comportement (effets très petits à petits) ; le contrôle dur et le contrôle psychologique vont avec le plus de troubles ; liens dans les deux sens.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/dev0000295',
  },
  {
    id: 'pinquart-kauser-2018',
    texte:
      'Pinquart, M., & Kauser, R. (2018). Do the associations of parenting styles with behavior problems and academic achievement vary by culture? Results from a meta-analysis. Cultural Diversity and Ethnic Minority Psychology, 24(1), 75–100. https://doi.org/10.1037/cdp0000149',
    // Résumé lu par PubMed (PMID 28394165) : 428 études ; plus de ressemblances que de différences entre groupes et régions ; dans toutes les régions, le style chaleureux et ferme va avec au moins un résultat positif.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/cdp0000149',
  },
  {
    id: 'leijten-2019',
    texte:
      'Leijten, P., Gardner, F., Melendez-Torres, G. J., van Aar, J., Hutchings, J., Schulz, S., Knerr, W., & Overbeek, G. (2019). Meta-analyses: Key parenting program components for disruptive child behavior. Journal of the American Academy of Child and Adolescent Psychiatry, 58(2), 180–190. https://doi.org/10.1016/j.jaac.2018.07.900',
    // Résumé relu par PubMed (PMID 30738545) le 18 décembre 2026 : 154 essais ; les effets des programmes sur les troubles du comportement croissent de la prévention (d = 0,21) au traitement (d = 0,69) ; sur 26 techniques, trois vont avec de meilleurs effets : le renforcement positif, le compliment en particulier, et les conséquences naturelles ou logiques ; aucune technique ne va avec de meilleurs effets à long terme (42 essais).
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1016/j.jaac.2018.07.900',
  },
  {
    id: 'gershoff-2016',
    texte:
      'Gershoff, E. T., & Grogan-Kaylor, A. (2016). Spanking and child outcomes: Old controversies and new meta-analyses. Journal of Family Psychology, 30(4), 453–469. https://doi.org/10.1037/fam0000191',
    // Résumé lu par PubMed (PMID 27055181) : 111 effets, 160 927 enfants ; 13 des 17 effets moyens lient la fessée à plus de risques pour l'enfant ; effets proches de ceux de la maltraitance physique, quel que soit le plan d'étude. Corrélations.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/fam0000191',
  },
  {
    id: 'van-dijk-2020',
    texte:
      'van Dijk, R., van der Valk, I. E., Deković, M., & Branje, S. (2020). A meta-analysis on interparental conflict, parenting, and child adjustment in divorced families: Examining mediation using meta-analytic structural equation models. Clinical Psychology Review, 79, 101861. https://doi.org/10.1016/j.cpr.2020.101861 (correction : 2021, 88, 102060)',
    // Résumé lu par PubMed (PMID 32512420) : 115 échantillons, 24 854 familles séparées ; le conflit entre parents va avec plus de difficultés chez l'enfant (petits effets), en partie par une parentalité plus hostile, moins structurante, et la confusion des rôles. Correction publiée en 2021.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1016/j.cpr.2020.101861',
  },
  {
    id: 'taras-2010',
    texte:
      'Taras, V., Kirkman, B. L., & Steel, P. (2010). Examining the impact of Culture’s Consequences: A three-decade, multilevel, meta-analytic review of Hofstede’s cultural value dimensions. Journal of Applied Psychology, 95(3), 405–439. https://doi.org/10.1037/a0018938',
    // Résumé lu (recherche/04) : 598 études, plus de 200 000 personnes ; les valeurs mesurées chez chaque personne prédisent faiblement les comportements individuels (rho = 0,18) ; plus nettement les attitudes et les émotions. Un erratum existe.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/a0018938',
  },
  {
    id: 'oyserman-2002',
    texte:
      'Oyserman, D., Coon, H. M., & Kemmelmeier, M. (2002). Rethinking individualism and collectivism: Evaluation of theoretical assumptions and meta-analyses. Psychological Bulletin, 128(1), 3–72.',
    // Résumé lu par PubMed (PMID 11843547) : les Américains d'origine européenne ne sont pas plus individualistes que les Afro-Américains ou les Latinos, ni moins collectivistes que les Japonais ou les Coréens ; parmi les Asiatiques, seuls les Chinois montrent de grands écarts.
    type: 'meta-analyse',
    niveau: 'A',
  },
  {
    id: 'brett-2021',
    texte:
      'Brett, J. M., Ramirez-Marin, J., & Galoni, C. (2021). Negotiation strategy: A cross-cultural meta-analytic evaluation of theory and measurement. Negotiation and Conflict Management Research, 14(4), 231–265. https://doi.org/10.34891/20210918-525',
    // Résumé lu (recherche/04) : 76 échantillons, 3 899 négociations ; les modèles de stratégie prédisent les gains communs dans les échantillons occidentaux, pas en Asie de l'Est, du Sud, ni au Moyen-Orient. Aucun échantillon africain.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.34891/20210918-525',
  },
  {
    id: 'karliner-2007',
    texte:
      'Karliner, L. S., Jacobs, E. A., Chen, A. H., & Mutha, S. (2007). Do professional interpreters improve clinical care for patients with limited English proficiency? A systematic review of the literature. Health Services Research, 42(2), 727–754. https://doi.org/10.1111/j.1475-6773.2006.00629.x',
    // Résumé lu par PubMed (PMID 17362215) : 28 études ; les interprètes professionnels vont avec de meilleurs soins que les interprètes improvisés, et rapprochent la qualité de celle des patients sans barrière de langue. Études surtout américaines.
    type: 'article',
    niveau: 'B',
    doi: '10.1111/j.1475-6773.2006.00629.x',
  },
  {
    id: 'flores-2005',
    texte:
      'Flores, G. (2005). The impact of medical interpreter services on the quality of health care: A systematic review. Medical Care Research and Review, 62(3), 255–299. https://doi.org/10.1177/1077558705275416',
    // Résumé lu par PubMed (PMID 15894705) : 36 articles ; plus d'erreurs avec des interprètes improvisés non formés ; conséquences sérieuses possibles pour les patients avec un trouble mental ; meilleurs soins avec des interprètes formés.
    type: 'article',
    niveau: 'B',
    doi: '10.1177/1077558705275416',
  },
  {
    id: 'macnamara-2014',
    texte:
      'Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). Deliberate practice and performance in music, games, sports, education, and professions: A meta-analysis. Psychological Science, 25(8), 1608–1618. https://doi.org/10.1177/0956797614535810 (correction : 2018, 29(7), 1202–1204)',
    // Résumé lu par PubMed (PMID 24986855) : la pratique délibérée explique 26 % des différences de performance dans les jeux, 21 % en musique, 18 % dans le sport, 4 % dans les études, moins de 1 % dans les professions. Correction de 2018 non lue : chiffres non repris dans les fiches.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1177/0956797614535810',
  },
  {
    id: 'tannenbaum-2013',
    texte:
      'Tannenbaum, S. I., & Cerasoli, C. P. (2013). Do team and individual debriefs enhance performance? A meta-analysis. Human Factors, 55(1), 231–245. https://doi.org/10.1177/0018720812448394',
    // Résumé lu par PubMed (PMID 23516804) : 46 échantillons, 2 136 personnes ; environ 25 % (d = 0,67), conclusion « 20 à 25 % » ; effet proche en équipe et seul, en simulation et en situation réelle, en médecine et ailleurs ; rôle possible de l'animation et de la structure. Débriefings de tâches, pas de négociations.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1177/0018720812448394',
  },
  {
    id: 'fehr-2010',
    texte:
      'Fehr, R., Gelfand, M. J., & Nag, M. (2010). The road to forgiveness: A meta-analytic synthesis of its situational and dispositional correlates. Psychological Bulletin, 136(5), 894–914. https://doi.org/10.1037/a0019993. Correction : Psychological Bulletin, 137(2), 366.',
    // Résumé lu par PubMed (PMID 20804242) : 175 études, 26 006 personnes ; excuse r = 0,42 ; intention perçue r = -0,49 ; empathie r = 0,51. Corrélations.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/a0019993',
  },
  {
    id: 'hueffmeier-2014',
    texte:
      'Hüffmeier, J., Freund, P. A., Zerres, A., Backhaus, K., & Hertel, G. (2014). Being tough or being nice? A meta-analysis on the impact of hard- and softline strategies in distributive negotiations. Journal of Management, 40(3), 866–892. https://doi.org/10.1177/0149206311423788',
    // Résumé lu (université d'Amsterdam) : 34 études de négociations distributives (titre) ; dur = plus de gain économique, doux = meilleur ressenti ; la douceur ne l'emporte pas quand la rupture coûte cher.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1177/0149206311423788',
  },
  {
    id: 'shaw-2003',
    texte:
      'Shaw, J. C., Wild, E., & Colquitt, J. A. (2003). To justify or excuse? A meta-analytic review of the effects of explanations. Journal of Applied Psychology, 88(3), 444–458. https://doi.org/10.1037/0021-9010.88.3.444',
    // Résumé lu par PubMed (PMID 12814294) : 54 échantillons ; effets forts sur la justice perçue et sur coopération, représailles et retrait ; plus forts après une issue défavorable, et pour une excuse (cause extérieure) que pour une justification.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/0021-9010.88.3.444',
  },
  {
    id: 'petrowsky-2025',
    texte:
      'Petrowsky, H. M., Boecker, L., Escher, Y. A., Frech, M.-L., Friese, M., Galinsky, A. D., Gunia, B., Lee, A. J., Schaerer, M., Schweinsberg, M., Soliman, M., Swaab, R., Troll, E. S., Weber, M., & Loschelder, D. D. (2025). The power and peril of first offers in negotiations: A conceptual, meta-analytic, and experimental synthesis. Organizational Behavior and Human Decision Processes, 191, Article 104448. https://doi.org/10.1016/j.obhdp.2025.104448',
    // Résumé lu (université de Leuphana, vérifié le 18 décembre 2026) : 90 études, 374 effets, 16 334 personnes ; avantage du premier g = 0,42 ; offre ambitieuse g = 1,14 ; ruptures g = -0,42 ; valeur ressentie du destinataire g = -0,40 ; effets plus faibles quand les sujets sont nombreux.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1016/j.obhdp.2025.104448',
  },
  {
    id: 'orr-guthrie-2006',
    texte:
      'Orr, D., & Guthrie, C. (2006). Anchoring, information, expertise, and negotiation: New insights from meta-analysis. Ohio State Journal on Dispute Resolution, 21(3), 597. https://ir.vanderbilt.edu/handle/1803/7415',
    // Texte lu : 16 articles, 19 résultats, corrélation d'environ 0,5, plus faible avec plus d'information.
    type: 'meta-analyse',
    niveau: 'A',
    url: 'https://ir.vanderbilt.edu/handle/1803/7415',
  },
  {
    id: 'thompson-hrebec-1996',
    texte:
      'Thompson, L., & Hrebec, D. (1996). Lose-lose agreements in interdependent decision making. Psychological Bulletin, 120(3), 396–409. https://doi.org/10.1037/0033-2909.120.3.396',
    // Résumé lu (université) : 32 expériences ; intérêts compatibles souvent manqués, accords « perdant-perdant », parfois même quand la compatibilité est vue.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/0033-2909.120.3.396',
  },
  {
    id: 'zetik-stuhlmacher-2002',
    texte:
      'Zetik, D. C., & Stuhlmacher, A. F. (2002). Goal setting and negotiation performance: A meta-analysis. Group Processes & Intergroup Relations, 5(1), 35–52. https://doi.org/10.1177/1368430202005001537',
    // Résumé lu (recherche/01) : 22 rapports ; un but précis et difficile rapporte plus qu'un but vague ou facile.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1177/1368430202005001537',
  },
  {
    id: 'bond-depaulo-2006',
    texte:
      'Bond, C. F., Jr., & DePaulo, B. M. (2006). Accuracy of deception judgments. Personality and Social Psychology Review, 10(3), 214–234. https://doi.org/10.1207/s15327957pspr1003_2',
    // Lu (recherche/06) : 206 documents ; 54 % de bonnes réponses en moyenne, le hasard donne 50 %.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1207/s15327957pspr1003_2',
  },
  {
    id: 'de-dreu-2000',
    texte:
      'De Dreu, C. K. W., Weingart, L. R., & Kwon, S. (2000). Influence of social motives on integrative negotiation: A meta-analytic review and test of two theories. Journal of Personality and Social Psychology, 78(5), 889–905. https://doi.org/10.1037/0022-3514.78.5.889',
    // Résumé lu (recherche/01) : 28 études ; le souci de l'autre améliore le résultat commun seulement avec une forte résistance à céder.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/0022-3514.78.5.889',
  },
  {
    id: 'sharma-2020',
    texte:
      'Sharma, S., Elfenbein, H. A., Sinha, R., & Bottom, W. P. (2020). The effects of emotional expressions in negotiation: A meta-analysis and future directions for research. Human Performance, 33(4), 331–353. https://doi.org/10.1080/08959285.2020.1783667',
    // Résumé lu : 64 études ; les émotions négatives augmentent les concessions et baissent la confiance.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1080/08959285.2020.1783667',
  },
  {
    id: 'kluger-2024',
    texte:
      'Kluger, A. N., Lehmann, M., Aguinis, H., Itzchakov, G., Gordoni, G., Zyberaj, J., & Bakaç, C. (2024). A meta-analytic systematic review and theory of the effects of perceived listening on work outcomes. Journal of Business and Psychology, 39(2), 295–344. https://doi.org/10.1007/s10869-023-09897-5',
    // Lu le 18 décembre 2026 (texte intégral, page de l'éditeur) : méta-analyse de 122 articles, 144 échantillons, 664 tailles d'effet, environ 400 000 observations ; lien moyen r = 0,39 entre se sentir écouté et résultats au travail ; presque tout est corrélationnel, surtout des questionnaires auto-déclarés, ce qui gonfle les liens ; très peu d'expériences ; hétérogénéité forte.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1007/s10869-023-09897-5',
  },

  {
    id: 'gollwitzer-sheeran-2006',
    texte:
      'Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. Advances in Experimental Social Psychology, 38, 69–119. https://doi.org/10.1016/S0065-2601(06)38002-1',
    // Lu le 18 décembre 2026 (résumé via Semantic Scholar, pas la page de l'éditeur) : méta-analyse de 94 tests indépendants ; les plans « si… alors… » ont un effet moyen à grand sur l'atteinte de buts (d = 0,65) ; deux mécanismes soutenus (opportunités plus accessibles, réponses automatisées). Population et domaines non lus.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1016/S0065-2601(06)38002-1',
  },

  {
    id: 'bosshard-gomez-2024',
    texte:
      'Bosshard, M., & Gomez, P. (2024). Effectiveness of stress arousal reappraisal and stress-is-enhancing mindset interventions on task performance outcomes: A meta-analysis of randomized controlled trials. Scientific Reports, 14, Article 7923. https://doi.org/10.1038/s41598-024-58408-w',
    // Résumé lu par PubMed (PMID 38575696) et texte intégral le 18 décembre 2026 : méta-analyse d'essais randomisés, 44 tailles d'effet issues de 35 études (5 638 personnes non cliniques, âge moyen 22,6 ans, 65 % de femmes) ; petit gain de performance (d = 0,23) ; corrigé du biais de publication (trim-and-fill, 11 études manquantes) d = 0,14, IC 0,04 à 0,24 ; gain plus net pour les interventions mixtes (k = 5) ; hétérogénéité modérée (I² = 52,6 %) ; effets surtout à court terme.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1038/s41598-024-58408-w',
  },
  {
    id: 'fincham-2023',
    texte:
      'Fincham, G. W., Strauss, C., Montero-Marin, J., & Cavanagh, K. (2023). Effect of breathwork on stress and mental health: A meta-analysis of randomised-controlled trials. Scientific Reports, 13, Article 432. https://doi.org/10.1038/s41598-022-27247-y',
    // Résumé lu par PubMed (PMID 36624160) et texte intégral le 18 décembre 2026 : méta-analyse de 12 essais randomisés (785 adultes) sur le stress déclaré ; effet petit à moyen (g = -0,35, IC -0,55 à -0,14) ; 10 essais sur 12 sur la respiration lente, 2 sur la respiration rapide ; risque de biais : 3 essais élevé, 9 avec réserves, aucun faible ; pas de sous-groupe par diagnostic, un seul essai en santé mentale (g = -0,26, non significatif) ; durée et fréquence variables.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1038/s41598-022-27247-y',
  },
  {
    id: 'saunders-1996',
    texte:
      'Saunders, T., Driskell, J. E., Johnston, J. H., & Salas, E. (1996). The effect of stress inoculation training on anxiety and performance. Journal of Occupational Health Psychology, 1(2), 170–186. https://doi.org/10.1037/1076-8998.1.2.170',
    // Résumé lu par PubMed (PMID 9547044) le 18 décembre 2026 : méta-analyse de 37 études, 70 tests, 1 837 participants ; l'entraînement à l'inoculation du stress réduit l'anxiété de performance, l'anxiété d'état et améliore la performance sous stress ; aucun modérateur (expérience du formateur, cadre, population) ne limite l'effet. Publication ancienne (1996).
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/1076-8998.1.2.170',
  },
  {
    id: 'webb-2012',
    texte:
      'Webb, T. L., Miles, E., & Sheeran, P. (2012). Dealing with feeling: A meta-analysis of the effectiveness of strategies derived from the process model of emotion regulation. Psychological Bulletin, 138(4), 775–808. https://doi.org/10.1037/a0027600',
    // Résumé lu par PubMed (PMID 22582737) le 18 décembre 2026 : méta-analyse de 306 comparaisons expérimentales de stratégies de régulation des émotions ; déplacer l'attention : aucun effet (d = 0,00) ; moduler la réponse : petit (0,16) ; changer la lecture : petit à moyen (0,36) ; recul d'observateur (« perspective taking ») 0,45 ; distraction 0,27 ; supprimer l'expression 0,32 ; supprimer le ressenti (-0,04) ou les pensées (-0,12) : aucun effet ; résultats mesurés en laboratoire.
    type: 'meta-analyse',
    niveau: 'A',
    doi: '10.1037/a0027600',
  },

  // B
  {
    id: 'loewenstein-1999',
    texte:
      'Loewenstein, J., Thompson, L., & Gentner, D. (1999). Analogical encoding facilitates knowledge transfer in negotiation. Psychonomic Bulletin & Review, 6(4), 586–597. https://doi.org/10.3758/BF03212967',
    // Résumé lu (recherche/01) : 2 expériences ; comparer deux cas fait appliquer la stratégie environ trois fois plus souvent.
    type: 'etude',
    niveau: 'B',
    doi: '10.3758/BF03212967',
  },
  {
    id: 'rogers-2017',
    texte:
      'Rogers, T., Zeckhauser, R., Gino, F., Norton, M. I., & Schweitzer, M. E. (2017). Artful paltering: The risks and rewards of using truthful statements to mislead others. Journal of Personality and Social Psychology, 112(3), 456–473. https://doi.org/10.1037/pspi0000081',
    // Résumé lu par PubMed (PMID 27936834) : 2 études pilotes et 6 expériences ; courant en négociation, souvent préféré au mensonge ; plus de gain, plus de ruptures, réputation abîmée ; jugé particulièrement malhonnête face à une question directe. Non rétracté d'après PubMed, vérifié le 18 décembre 2026.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/pspi0000081',
  },
  {
    id: 'schweitzer-croson-1999',
    texte:
      'Schweitzer, M. E., & Croson, R. (1999). Curtailing deception: The impact of direct questions on lies and omissions. International Journal of Conflict Management, 10(3), 225–248. https://doi.org/10.1108/eb022825',
    // Résumé lu chez l'éditeur : 2 études (80 personnes, 74 duos) ; les questions directes réduisent les omissions, peuvent augmenter les mensonges directs.
    type: 'etude',
    niveau: 'B',
    doi: '10.1108/eb022825',
  },
  {
    id: 'minson-2018',
    texte:
      'Minson, J. A., VanEpps, E. M., Yip, J. A., & Schweitzer, M. E. (2018). Eliciting the truth, the whole truth, and nothing but the truth: The effect of question phrasing on deception. Organizational Behavior and Human Decision Processes, 147, 76–93. https://doi.org/10.1016/j.obhdp.2018.05.006',
    // Texte lu (version de l'auteur) : 4 études ; les questions qui supposent un problème obtiennent plus d'aveux ; pour un problème rare, celui qui les pose est moins bien jugé.
    type: 'etude',
    niveau: 'B',
    doi: '10.1016/j.obhdp.2018.05.006',
  },
  {
    id: 'de-dreu-2003',
    texte:
      'De Dreu, C. K. W. (2003). Time pressure and closing of the mind in negotiation. Organizational Behavior and Human Decision Processes, 91(2), 280–295. https://doi.org/10.1016/S0749-5978(03)00022-0',
    // Résumé lu (université d'Amsterdam) : 2 études ; sous pression du temps, besoin de conclure, plus de stéréotypes, accords moins intégratifs.
    type: 'etude',
    niveau: 'B',
    doi: '10.1016/S0749-5978(03)00022-0',
  },
  {
    id: 'thompson-1991',
    texte:
      'Thompson, L. L. (1991). Information exchange in negotiation. Journal of Experimental Social Psychology, 27(2), 161–179. https://doi.org/10.1016/0022-1031(91)90020-7',
    // Résumé lu (page de l'université) : 2 expériences, donner ou chercher l'information suffit d'un seul côté.
    type: 'etude',
    niveau: 'B',
    doi: '10.1016/0022-1031(91)90020-7',
  },
  {
    id: 'leonardelli-2019',
    texte:
      'Leonardelli, G. J., Gu, J., McRuer, G., Medvec, V. H., & Galinsky, A. D. (2019). Multiple equivalent simultaneous offers (MESOs) reduce the negotiator dilemma: How a choice of first offers increases economic and relational outcomes. Organizational Behavior and Human Decision Processes, 152, 64–83. https://doi.org/10.1016/j.obhdp.2019.01.007',
    // Résumé lu (recherche/01) : six expériences en laboratoire ; repère plus fort, offres jugées plus sincères, option attractive plus probable, réputation de coopération.
    type: 'etude',
    niveau: 'B',
    doi: '10.1016/j.obhdp.2019.01.007',
  },
  {
    id: 'magee-2007',
    texte:
      'Magee, J. C., Galinsky, A. D., & Gruenfeld, D. H. (2007). Power, propensity to negotiate, and moving first in competitive interactions. Personality and Social Psychology Bulletin, 33(2), 200–212. https://doi.org/10.1177/0146167206294413',
    // Résumé lu par PubMed (PMID 17259581) : 5 expériences.
    type: 'etude',
    niveau: 'B',
    doi: '10.1177/0146167206294413',
  },
  {
    id: 'schaerer-2015',
    texte:
      'Schaerer, M., Swaab, R. I., & Galinsky, A. D. (2015). Anchors weigh more than power: Why absolute powerlessness liberates negotiators to achieve better outcomes. Psychological Science, 26(2), 170–181. https://doi.org/10.1177/0956797614558718',
    // Résumé lu par PubMed (PMID 25502144) : un plan faible baisse la première offre ; l'effet disparaît avec un contre-repère ; nombre d'expériences non précisé.
    type: 'etude',
    niveau: 'B',
    doi: '10.1177/0956797614558718',
  },
  {
    id: 'galinsky-mussweiler-2001',
    texte:
      'Galinsky, A. D., & Mussweiler, T. (2001). First offers as anchors: The role of perspective-taking and negotiator focus. Journal of Personality and Social Psychology, 81(4), 657–669. https://doi.org/10.1037/0022-3514.81.4.657',
    // Résumé lu par PubMed (PMID 11642352) : 3 expériences.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/0022-3514.81.4.657',
  },
  {
    id: 'brett-pinkley-jackofsky-1996',
    texte:
      'Brett, J. F., Pinkley, R. L., & Jackofsky, E. F. (1996). Alternatives to having a BATNA in dyadic negotiation: The influence of goals, self-efficacy, and alternatives on negotiated outcomes. International Journal of Conflict Management, 7(2), 121–138. https://doi.org/10.1108/eb022778',
    // Résumé seul, lu chez l'éditeur : avec une solution de rechange, plus de gain et une plus grande part ; avec un but ou la confiance en soi, plus de ruptures.
    type: 'etude',
    niveau: 'C',
    doi: '10.1108/eb022778',
  },
  {
    id: 'galinsky-mussweiler-medvec-2002',
    texte:
      'Galinsky, A. D., Mussweiler, T., & Medvec, V. H. (2002). Disconnecting outcomes and evaluations: The role of negotiator focus. Journal of Personality and Social Psychology, 83(5), 1131–1140. https://doi.org/10.1037/0022-3514.83.5.1131',
    // Résumé lu par PubMed (PMID 12416917) : 3 expériences ; seule la dernière teste le rappel du seuil.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/0022-3514.83.5.1131',
  },
  {
    id: 'hossiep-2020',
    texte:
      'Hossiep, R., Harnack, K., & Bürkner, P.-C. (2020). Goal setting in distributive and integrative negotiations: A meta-analysis [Prépublication]. PsyArXiv. https://paulbuerkner.com/publications/pdf/2020__Hossiep_et_al__PsyArXiv.pdf',
    // Texte intégral lu : 32 études, 180 effets ; but difficile : effet net sur le résultat individuel, aucun effet sur le résultat commun ; but précis : aucun effet (vérifié le 18 décembre 2026). Méta-analyse non relue par des pairs, d'où le niveau B.
    type: 'meta-analyse',
    niveau: 'B',
    url: 'https://paulbuerkner.com/publications/pdf/2020__Hossiep_et_al__PsyArXiv.pdf',
  },
  {
    id: 'adam-2010',
    texte:
      'Adam, H., Shirako, A., & Maddux, W. W. (2010). Cultural variance in the interpersonal effects of anger in negotiations. Psychological Science, 21(6), 882–889. https://doi.org/10.1177/0956797610370755',
    // Résumé lu par PubMed (PMID 20483822) le 18 décembre 2026 : trois études (un scénario hypothétique, une simulation par ordinateur, une manipulation des normes) ; exprimer de la colère obtient des concessions plus grandes d'Américains d'origine européenne et plus petites d'Asiatiques et d'Américains d'origine asiatique ; l'écart s'explique par des normes culturelles sur ce qui est convenable, car inverser la norme inverse l'effet.
    type: 'interculturel',
    niveau: 'B',
    doi: '10.1177/0956797610370755',
  },
  {
    id: 'galinsky-2008',
    texte:
      'Galinsky, A. D., Maddux, W. W., Gilin, D., & White, J. B. (2008). Why it pays to get inside the head of your opponent: The differential effects of perspective taking and empathy in negotiations. Psychological Science, 19(4), 378–384. https://doi.org/10.1111/j.1467-9280.2008.02096.x',
    // Résumé lu par PubMed (PMID 18399891) le 18 décembre 2026 : trois études, mesures individuelles et manipulations ; la prise de perspective augmente la découverte d'accords cachés et la création et la prise de valeur ; l'empathie est moins avantageuse et parfois nuisible. Le test direct de l'écart est non significatif dans les études 2 et 3 (commentaire du dépôt, à confirmer dans le texte).
    type: 'etude',
    niveau: 'B',
    doi: '10.1111/j.1467-9280.2008.02096.x',
  },
  {
    id: 'gilin-2013',
    texte:
      'Gilin, D., Maddux, W. W., Carpenter, J., & Galinsky, A. D. (2013). When to use your head and when to use your heart: The differential value of perspective-taking versus empathy in competitive interactions. Personality and Social Psychology Bulletin, 39(1), 3–16. https://doi.org/10.1177/0146167212465320',
    // Résumé lu par PubMed (PMID 23150199) le 18 décembre 2026 : quatre études ; la prise de perspective, pas l'empathie, prédit la performance dans un jeu de guerre qui demande de comprendre les intentions de l'adversaire ; l'empathie vaut mieux dans un jeu de coalition qui demande de jauger les liens entre personnes ; la prise de perspective est plus exacte pour comprendre ce que l'autre pense, l'empathie pour ce qu'il ressent ; le succès dépend de l'adéquation entre la tâche et la compétence.
    type: 'etude',
    niveau: 'B',
    doi: '10.1177/0146167212465320',
  },
  {
    id: 'van-kleef-2004a',
    texte:
      'Van Kleef, G. A., De Dreu, C. K. W., & Manstead, A. S. R. (2004). The interpersonal effects of anger and happiness in negotiations. Journal of Personality and Social Psychology, 86(1), 57–76. https://doi.org/10.1037/0022-3514.86.1.57',
    // Résumé lu par PubMed (PMID 14717628) le 18 décembre 2026 : trois expériences de négociation par ordinateur où l'on apprend l'émotion de l'adversaire ; on cède plus à un adversaire en colère qu'à un adversaire content (les témoins sont entre les deux) ; effet dû à l'inférence de sa limite ; effet absent quand l'autre a déjà fait de grandes concessions ; la colère communiquée provoque de la peur.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/0022-3514.86.1.57',
  },
  {
    id: 'van-kleef-2004b',
    texte:
      'Van Kleef, G. A., De Dreu, C. K. W., & Manstead, A. S. R. (2004). The interpersonal effects of emotions in negotiations: A motivated information processing approach. Journal of Personality and Social Psychology, 87(4), 510–528. https://doi.org/10.1037/0022-3514.87.4.510',
    // Résumé lu par PubMed (PMID 15491275) le 18 décembre 2026 : trois expériences de négociation par ordinateur ; on cède plus à un adversaire en colère qu'à un adversaire content, mais seulement avec un faible besoin de clôture cognitive, sous faible pression de temps et avec un faible pouvoir ; ces conditions favorisent le traitement de l'information.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/0022-3514.87.4.510',
  },
  {
    id: 'brooks-2014',
    texte:
      'Brooks, A. W. (2014). Get excited: Reappraising pre-performance anxiety as excitement. Journal of Experimental Psychology: General, 143(3), 1144–1158. https://doi.org/10.1037/a0035325',
    // Résumé lu par PubMed (PMID 24364682) le 18 décembre 2026 : plusieurs études (chant en karaoké, prise de parole, mathématiques) ; relire l'anxiété comme de l'excitation (« je suis excité ») fait mieux ressentir l'excitation et améliore la performance, comparé à essayer de se calmer ; effet obtenu par un auto-message court ; nombre de personnes non lu dans le résumé.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/a0035325',
  },
  {
    id: 'brooks-schweitzer-2011',
    texte:
      'Brooks, A. W., & Schweitzer, M. E. (2011). Can Nervous Nelly negotiate? How anxiety causes negotiators to make low first offers, exit early, and earn less profit. Organizational Behavior and Human Decision Processes, 115(1), 43–54. https://doi.org/10.1016/j.obhdp.2011.01.008',
    // Copie en accès libre lue (recherche/12, version de travail) : une enquête pilote et 4 expériences avec des étudiants, anxiété provoquée ; les anxieux attendent moins, font de plus basses premières offres, sortent plus tôt, gagnent moins.
    type: 'etude',
    niveau: 'B',
    doi: '10.1016/j.obhdp.2011.01.008',
  },
  {
    id: 'kross-2014',
    texte:
      'Kross, E., Bruehlman-Senecal, E., Park, J., Burson, A., Dougherty, A., Shablack, H., Bremner, R., Moser, J., & Ayduk, O. (2014). Self-talk as a regulatory mechanism: How you do it matters. Journal of Personality and Social Psychology, 106(2), 304–324. https://doi.org/10.1037/a0035173',
    // Résumé lu par PubMed (PMID 24467424) le 18 décembre 2026 : sept études (585 personnes) ; se parler avec son prénom ou « tu » plutôt que « je » donne plus de recul, une meilleure performance jugée par des observateurs lors d'une première impression et d'un discours, moins de détresse, moins de ruminations après, et une lecture plus « défi » que « menace » ; une méta-analyse interne montre que l'anxiété sociale ne change pas l'effet ; même équipe.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/a0035173',
  },
  {
    id: 'curhan-2022',
    texte:
      'Curhan, J. R., Overbeck, J. R., Cho, Y., Zhang, T., & Yang, Y. (2022). Silence is golden: Extended silence, deliberative mindset, and value creation in negotiation. Journal of Applied Psychology, 107(1), 78–94. https://doi.org/10.1037/apl0000877',
    // Résumé lu par PubMed (PMID 33764081) le 18 décembre 2026 : quatre études de négociation à deux ; les pauses silencieuses d'au moins 3 secondes vont avec la création de valeur (étude 1, corrélation), demander d'en faire mène à créer de la valeur (étude 2) ; mécanisme : état d'esprit plus délibératif et moins de pensée « gâteau fixe » ; aucun lien trouvé entre silence et part de valeur prise ou satisfaction de l'autre ; le silence du statut le plus élevé aide, celui du statut le plus bas non (étude 3).
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/apl0000877',
  },
  {
    id: 'huang-2017',
    texte:
      'Huang, K., Yeomans, M., Brooks, A. W., Minson, J., & Gino, F. (2017). It doesn’t hurt to ask: Question-asking increases liking. Journal of Personality and Social Psychology, 113(3), 430–452. https://doi.org/10.1037/pspi0000097. Correctif publié en 2025 : Journal of Personality and Social Psychology, 128(3), 669. https://doi.org/10.1037/pspi0000491',
    // Résumé lu par PubMed (PMID 28447835) le 18 décembre 2026 : trois études de conversations en direct (deux en ligne entre inconnus, une de rencontres rapides) ; poser plus de questions, surtout de suivi, va avec être mieux apprécié ; demander de poser plus de questions augmente la perception de réceptivité ; les personnes n'anticipent pas cet effet ; l'étude 3 est contestée (kluger-malloy-2019). Un correctif a été publié en 2025.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/pspi0000097',
  },
  {
    id: 'itzchakov-2017',
    texte:
      'Itzchakov, G., Kluger, A. N., & Castro, D. R. (2017). I am aware of my inconsistencies but can tolerate them: The effect of high quality listening on speakers’ attitude ambivalence. Personality and Social Psychology Bulletin, 43(1), 105–120. https://doi.org/10.1177/0146167216675339. Erratum : Personality and Social Psychology Bulletin, 43(7), 1065. https://doi.org/10.1177/0146167217712522',
    // Résumé lu par PubMed (PMID 27856728) le 18 décembre 2026 : quatre expériences de laboratoire qui manipulent l'écoute de qualité ; mieux écoutés, les orateurs voient plus leurs contradictions (ambivalence objective), tolèrent mieux ces contradictions et ont des attitudes moins extrêmes ; l'effet passerait par moins d'anxiété sociale et moins de défense (mécanismes proposés) ; effet plus fort pour les plus anxieux. Erratum publié en 2017.
    type: 'etude',
    niveau: 'B',
    doi: '10.1177/0146167216675339',
  },
  {
    id: 'itzchakov-2024',
    texte:
      'Itzchakov, G., Weinstein, N., Leary, M., Saluk, D., & Amar, M. (2024). Listening to understand: The role of high-quality listening on speakers’ attitude depolarization during disagreements. Journal of Personality and Social Psychology, 126(2), 213–239. https://doi.org/10.1037/pspa0000366',
    // Résumé lu par PubMed (PMID 37917499) le 18 décembre 2026 : quatre expériences sur des désaccords ; écoute de qualité faible, moyenne ou haute manipulée par une vidéo (étude 1) puis en direct (études 2 à 4) ; mieux écouté, on se sent plus à l'aise et lié à l'autre, on réfléchit à son avis sans se défendre, et l'extrémité de l'avis baisse ; médiation sérielle ; effets généralisés à la certitude et à la moralité de l'avis.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/pspa0000366',
  },
  {
    id: 'talevski-2020',
    texte:
      'Talevski, J., Wong Shee, A., Rasmussen, B., Kemp, G., & Beauchamp, A. (2020). Teach-back: A systematic review of implementation and impacts. PLOS ONE, 15(4), Article e0231350. https://doi.org/10.1371/journal.pone.0231350',
    // Lu (recherche/10) : revue systématique de 20 études, sans méta-analyse (d'où le type article) ; 19 sur 20 rapportent un résultat principal positif ; qualité surtout moyenne. B pour l'éducation du patient.
    type: 'article',
    niveau: 'B',
    doi: '10.1371/journal.pone.0231350',
  },

  // C
  {
    id: 'edmondson-1999',
    texte:
      'Edmondson, A. (1999). Psychological safety and learning behavior in work teams. Administrative Science Quarterly, 44(2), 350–383. https://doi.org/10.2307/2666999',
    // Lu (recherche/03) : 51 équipes d'une entreprise ; sécurité psychologique liée aux comportements d'apprentissage, eux-mêmes liés à la performance.
    type: 'etude',
    niveau: 'C',
    doi: '10.2307/2666999',
  },
  {
    id: 'nembhard-2006',
    texte:
      'Nembhard, I. M., & Edmondson, A. C. (2006). Making it safe: The effects of leader inclusiveness and professional status on psychological safety and improvement efforts in health care teams. Journal of Organizational Behavior, 27(7), 941–966. https://doi.org/10.1002/job.413',
    // Lu (recherche/03) : 23 unités de réanimation néonatale ; l'inclusion par le responsable (inviter et apprécier les contributions) prédit la sécurité psychologique et réduit l'écart de statut.
    type: 'etude',
    niveau: 'C',
    doi: '10.1002/job.413',
  },
  {
    id: 'owens-2013',
    texte:
      'Owens, B. P., Johnson, M. D., & Mitchell, T. R. (2013). Expressed humility in organizations: Implications for performance, teams, and leadership. Organization Science, 24(5), 1517–1538. https://doi.org/10.1287/orsc.1120.0795',
    // Lu (recherche/03) : huit échantillons, corrélationnels ; la performance est liée à l'humilité de chaque membre ; l'humilité du responsable à la satisfaction, à l'engagement et à moins de départs.
    type: 'etude',
    niveau: 'C',
    doi: '10.1287/orsc.1120.0795',
  },
  {
    id: 'anderson-kilduff-2009',
    texte:
      'Anderson, C., & Kilduff, G. J. (2009). Why do dominant personalities attain influence in face-to-face groups? The competence-signaling effects of trait dominance. Journal of Personality and Social Psychology, 96(2), 491–503. https://doi.org/10.1037/a0014201',
    // Lu (recherche/03) : les personnes dominantes sont jugées plus compétentes par leur groupe, à compétence réelle égale.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/a0014201',
  },
  {
    id: 'yeager-2014',
    texte:
      'Yeager, D. S., Purdie-Vaughns, V., Garcia, J., Apfel, N., Brzustoski, P., Master, A., Hessert, W. T., Williams, M. E., & Cohen, G. L. (2014). Breaking the cycle of mistrust: Wise interventions to provide critical feedback across the racial divide. Journal of Experimental Psychology: General, 143(2), 804–824. https://doi.org/10.1037/a0033906',
    // Résumé lu par PubMed (PMID 23937186) : 3 expériences randomisées en double aveugle chez des collégiens et lycéens ; le professeur rend un texte avec des critiques ; un retour critique qui dit l'exigence haute et la conviction que l'élève peut l'atteindre augmente les révisions (étude 1) et la qualité du texte final (étude 2) ; effet plus fort chez les élèves qui se méfiaient de l'école. Effet surtout chez les élèves noirs ; l'étude 3 teste un autre programme. Rien sur l'acceptation de la critique en tant que telle.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/a0033906',
  },
  {
    id: 'stone-heen-2014',
    texte:
      'Stone, D., & Heen, S. (2014). Thanks for the feedback: The science and art of receiving feedback well. Viking.',
    // Compte rendu lu (recherche/03) : trois déclencheurs qui bloquent l'écoute d'un retour, sur le fond, sur la relation, sur l'identité. Livre de praticiens, sans données propres.
    type: 'ouvrage',
    niveau: 'D',
  },
  {
    id: 'schulz-hardt-2006',
    texte:
      'Schulz-Hardt, S., Brodbeck, F. C., Mojzisch, A., Kerschreiter, R., & Frey, D. (2006). Group decision making in hidden profile situations: Dissent as a facilitator for decision quality. Journal of Personality and Social Psychology, 91(6), 1080–1093. https://doi.org/10.1037/0022-3514.91.6.1080',
    // Résumé lu par PubMed (PMID 17144766) : 135 groupes de trois, un choix de recrutement ; quand tous préfèrent au départ la même option moins bonne, presque aucun groupe ne trouve la solution ; avec un désaccord, nettement plus, même si aucun avis de départ n'était juste ; l'effet passe par une discussion plus intense et moins orientée.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/0022-3514.91.6.1080',
  },
  {
    id: 'neily-2010',
    texte:
      'Neily, J., Mills, P. D., Young-Xu, Y., Carney, B. T., West, P., Berger, D. H., Mazzia, L. M., Paull, D. E., & Bagian, J. P. (2010). Association between implementation of a medical team training program and surgical mortality. JAMA, 304(15), 1693–1700. https://doi.org/10.1001/jama.2010.1506',
    // Résumé lu par PubMed (PMID 20959579) : étude rétrospective, 108 hôpitaux du système de santé des anciens combattants (États-Unis), 182 409 interventions chirurgicales ; programme avec briefings, débriefings et listes de contrôle au bloc ; mortalité annuelle en baisse de 18 % dans les 74 hôpitaux formés, de 7 % dans les 34 autres. Sans tirage au sort.
    type: 'etude',
    niveau: 'C',
    doi: '10.1001/jama.2010.1506',
  },
  {
    id: 'muller-2018',
    texte:
      'Müller, M., Jürgens, J., Redaèlli, M., Klingberg, K., Hautz, W. E., & Stock, S. (2018). Impact of the communication and patient hand-off tool SBAR on patient safety: A systematic review. BMJ Open, 8(8), e022202. https://doi.org/10.1136/bmjopen-2018-022202',
    // Résumé lu par PubMed (PMID 30139905) : 11 études (8 avant-après, 3 essais contrôlés), très différentes ; 26 critères pour les patients : 8 nettement améliorés, 11 décrits comme améliorés sans test statistique, 6 sans changement net, 1 baisse décrite ; preuve modérée selon le résumé, 9 études sur 11 de faible qualité ; surtout pour les appels téléphoniques d'infirmier à médecin.
    type: 'article',
    niveau: 'B',
    doi: '10.1136/bmjopen-2018-022202',
  },
  {
    id: 'has-saed-2014',
    texte:
      'Haute Autorité de santé. (2014). SAED : un guide pour faciliter la communication entre professionnels de santé. https://www.has-sante.fr/jcms/c_1776178',
    // Lu (recherche/03) : adaptation française de SBAR ; Situation, Antécédents, Évaluation, Demande ; pour la communication orale entre professionnels.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'okuyama-2014',
    texte:
      'Okuyama, A., Wagner, C., & Bijnen, B. (2014). Speaking up for patient safety by hospital-based health care professionals: A literature review. BMC Health Services Research, 14, 61. https://doi.org/10.1186/1472-6963-14-61',
    // Résumé lu par PubMed (PMID 24507747) : 26 études ; hésiter à parler peut contribuer aux erreurs de communication ; une formation peut améliorer la prise de parole ; comptent le risque perçu pour le patient, la clarté de la situation, le soutien de l'établissement, l'attitude des responsables, la peur des réactions.
    type: 'article',
    niveau: 'B',
    doi: '10.1186/1472-6963-14-61',
  },
  {
    id: 'hunziker-2011',
    texte:
      'Hunziker, S., Johansson, A. C., Tschan, F., Semmer, N. K., Rock, L., Howell, M. D., & Marsch, S. (2011). Teamwork and leadership in cardiopulmonary resuscitation. Journal of the American College of Cardiology, 57(24), 2381–2388. https://doi.org/10.1016/j.jacc.2011.03.017',
    // Résumé lu par PubMed (PMID 21658557) : revue surtout fondée sur des simulations ; une équipe longue à se constituer et un mauvais leadership vont avec des défauts de réanimation ; la formation au travail d'équipe et au leadership améliore la performance ensuite.
    type: 'article',
    niveau: 'B',
    doi: '10.1016/j.jacc.2011.03.017',
  },
  {
    id: 'du-2017',
    texte:
      'Du, M., Wang, X., Yin, S., Shu, W., Hao, R., Zhao, S., Rao, H., Yeung, W.-L., Jayaram, M. B., & Xia, J. (2017). De-escalation techniques for psychosis-induced aggression or agitation. Cochrane Database of Systematic Reviews, 4, CD009922. https://doi.org/10.1002/14651858.CD009922.pub2',
    // Résumé lu par PubMed (PMID 28368091) : revue Cochrane ; aucun essai randomisé n'a pu être inclus. La désescalade reste une bonne pratique sans preuve par essai.
    type: 'article',
    niveau: 'D',
    doi: '10.1002/14651858.CD009922.pub2',
  },
  {
    id: 'richmond-2012',
    texte:
      'Richmond, J. S., Berlin, J. S., Fishkind, A. B., Holloman, G. H., Zeller, S. L., Wilson, M. P., Rifai, M. A., & Ng, A. T. (2012). Verbal de-escalation of the agitated patient: Consensus statement of the American Association for Emergency Psychiatry Project BETA De-escalation Workgroup. Western Journal of Emergency Medicine, 13(1), 17–25. https://doi.org/10.5811/westjem.2011.9.6864',
    // Résumé lu par PubMed (PMID 22461917) : consensus d'experts ; trois temps, engager, collaborer, désescalader ; objectifs : sécurité de tous, aider le patient à reprendre le contrôle, éviter la contention et les mesures qui aggravent l'agitation.
    type: 'article',
    niveau: 'D',
    doi: '10.5811/westjem.2011.9.6864',
  },
  {
    id: 'garriga-2016',
    texte:
      'Garriga, M., Pacchiarotti, I., Kasper, S., Zeller, S. L., Allen, M. H., Vázquez, G., Baldaçara, L., San, L., et al. (2016). Assessment and management of agitation in psychiatry: Expert consensus. World Journal of Biological Psychiatry, 17(2), 86–128. https://doi.org/10.3109/15622975.2015.1132007',
    // Résumé lu par PubMed (PMID 26912127) : consensus d'experts (Delphi, 124 articles) ; chercher d'abord une cause médicale ; désescalade verbale et aménagement de l'environnement en premier ; contention en dernier recours.
    type: 'article',
    niveau: 'D',
    doi: '10.3109/15622975.2015.1132007',
  },
  {
    id: 'kleinman-1978',
    texte:
      'Kleinman, A., Eisenberg, L., & Good, B. (1978). Culture, illness, and care: Clinical lessons from anthropologic and cross-cultural research. Annals of Internal Medicine, 88(2), 251–258. https://doi.org/10.7326/0003-4819-88-2-251',
    // Résumé lu par PubMed (PMID 626456) et recherche/04 : distinction entre la maladie vue par le médecin et la maladie vécue par le patient ; recueillir le modèle explicatif du patient. Texte conceptuel, sans essai.
    type: 'article',
    niveau: 'D',
    doi: '10.7326/0003-4819-88-2-251',
  },
  {
    id: 'lewis-fernandez-2017',
    texte:
      'Lewis-Fernández, R., Aggarwal, N. K., Lam, P. C., Galfalvy, H., Weiss, M. G., Kirmayer, L. J., Paralikar, V., Deshpande, S. N., et al. (2017). Feasibility, acceptability and clinical utility of the Cultural Formulation Interview: Mixed-methods results from the DSM-5 international field trial. British Journal of Psychiatry, 210(4), 290–297. https://doi.org/10.1192/bjp.bp.116.193862',
    // Résumé lu par PubMed (PMID 28104738) : essai de terrain dans six pays, 318 patients et 75 cliniciens ; l'entretien de formulation culturelle est jugé faisable, acceptable et utile ; plus rapide après un premier usage.
    type: 'etude',
    niveau: 'C',
    doi: '10.1192/bjp.bp.116.193862',
  },
  {
    id: 'carrere-gottman-1999',
    texte:
      'Carrère, S., & Gottman, J. M. (1999). Predicting divorce among newlyweds from the first three minutes of a marital conflict discussion. Family Process, 38(3), 293–301. https://doi.org/10.1111/j.1545-5300.1999.00293.x',
    // Résumé lu par PubMed (PMID 10526767) : 124 jeunes couples ; le climat des trois premières minutes d'une discussion de conflit va avec le devenir du couple six ans plus tard. Étude d'observation.
    type: 'etude',
    niveau: 'C',
    doi: '10.1111/j.1545-5300.1999.00293.x',
  },
  {
    id: 'heyman-slep-2001',
    texte:
      'Heyman, R. E., & Slep, A. M. S. (2001). The hazards of predicting divorce without crossvalidation. Journal of Marriage and Family, 63(2), 473–479. https://doi.org/10.1111/j.1741-3737.2001.00473.x',
    // Lu (recherche/07) : les prédictions de divorce publiées n'étaient pas vérifiées sur d'autres couples ; dans leur démonstration, 90 % de bons classements dans l'échantillon de départ, environ 69 % sur un autre échantillon, et seulement 29 % des divorces annoncés se produisent.
    type: 'article',
    niveau: 'C',
    doi: '10.1111/j.1741-3737.2001.00473.x',
  },
  {
    id: 'ollendick-2016',
    texte:
      'Ollendick, T. H., Greene, R. W., Austin, K. E., Fraire, M. G., Halldorsdottir, T., Allen, K. B., Jarrett, M. A., Lewis, K. M., Whitmore Smith, M., Cunningham, N. R., Noguchi, R. J., Canavera, K., & Wolff, J. C. (2016). Parent management training and collaborative & proactive solutions: A randomized control trial for oppositional youth. Journal of Clinical Child and Adolescent Psychology, 45(5), 591–604. https://doi.org/10.1080/15374416.2015.1004681',
    // Résumé lu par PubMed (PMID 25751000) : 134 jeunes de 7 à 14 ans avec un trouble oppositionnel ; la résolution de problème à deux fait aussi bien que l'entraînement des parents ; environ la moitié sans diagnostic après, contre aucun sur liste d'attente. Un des auteurs a créé la méthode.
    type: 'etude',
    niveau: 'C',
    doi: '10.1080/15374416.2015.1004681',
  },
  {
    id: 'hellmann-wasserman-2017',
    texte:
      'Hellmann, T., & Wasserman, N. (2017). The first deal: The division of founder equity in new ventures. Management Science, 63(8), 2647–2666. https://doi.org/10.1287/mnsc.2016.2474',
    // Lu (recherche/03) : les équipes qui partagent les parts à égalité ont une valeur avant investissement plus faible à la première levée, mais le lien semble venir de différences entre équipes, sans cause démontrée.
    type: 'etude',
    niveau: 'C',
    doi: '10.1287/mnsc.2016.2474',
  },
  {
    id: 'wasserman-2012',
    texte:
      'Wasserman, N. (2012). The founder’s dilemmas: Anticipating and avoiding the pitfalls that can sink a startup. Princeton University Press.',
    // Données lues via la page de la Harvard Business School (recherche/03) : environ 10 000 fondateurs de près de 4 000 jeunes entreprises ; 73 % des équipes décident du partage des parts dans le premier mois, 33 % à parts égales. Recommandations : avis de l'auteur.
    type: 'ouvrage',
    niveau: 'D',
  },
  {
    id: 'adair-brett-2005',
    texte:
      'Adair, W. L., & Brett, J. M. (2005). The negotiation dance: Time, culture, and behavioral sequences in negotiation. Organization Science, 16(1), 33–51. https://doi.org/10.1287/orsc.1040.0102',
    // Résumé lu (recherche/04) : 236 duos enregistrés (audio) ; le rythme des échanges diffère selon la façon de communiquer ; rien n'est repris ici sur les duos mixtes.
    type: 'etude',
    niveau: 'C',
    doi: '10.1287/orsc.1040.0102',
  },
  {
    id: 'aslani-2016',
    texte:
      'Aslani, S., Ramirez-Marin, J., Brett, J., Yao, J., et al. (2016). Dignity, face, and honor cultures: A study of negotiation strategy and outcomes in three cultures. Journal of Organizational Behavior, 37(8), 1178–1201. https://doi.org/10.1002/job.2095',
    // Lu (recherche/04, dépôt Vlerick) : simulations aux États-Unis, en Chine et au Qatar ; avec une relation nouvelle, les cultures de la face et de l'honneur utilisent plus de stratégies compétitives. Pas de violence : une stratégie de début de relation.
    type: 'etude',
    niveau: 'C',
    doi: '10.1002/job.2095',
  },
  {
    id: 'gunia-2011',
    texte:
      'Gunia, B. C., Brett, J. M., Nandkeolyar, A. K., & Kamdar, D. (2011). Paying a price: Culture, trust, and negotiation consequences. Journal of Applied Psychology, 96(4), 774–789. https://doi.org/10.1037/a0021986',
    // Résumé lu (recherche/04) : des négociateurs indiens font moins confiance à leur vis-à-vis que des Américains ; cette méfiance envers la personne mène à des stratégies et des résultats plus faibles.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/a0021986',
  },
  {
    id: 'oetzel-2003',
    texte:
      'Oetzel, J. G., & Ting-Toomey, S. (2003). Face concerns in interpersonal conflict: A cross-cultural empirical test of the face negotiation theory. Communication Research, 30(6), 599–624. https://doi.org/10.1177/0093650203257841',
    // Lu (recherche/04) : 768 personnes de Chine, d'Allemagne, du Japon et des États-Unis ; le souci de sa face et de celle de l'autre porte une bonne partie de la variance expliquée, qui reste faible (19 à 21 %).
    type: 'etude',
    niveau: 'C',
    doi: '10.1177/0093650203257841',
  },
  {
    id: 'oberloskamp-2022',
    texte:
      'Oberloskamp, E. (2022). Terrorismusbekämpfung nach Olympia. Aus Politik und Zeitgeschichte, 36/2022. Bundeszentrale für politische Bildung. https://www.bpb.de/shop/zeitschriften/apuz/muenchen-1972-2022/512571/terrorismusbekaempfung-nach-olympia/',
    // Lu (recherche/05) : ni plan de crise, ni unité spéciale, ni négociateur formé ; décisions confuses, forces mal préparées ; la police relevait de la Bavière ; l'armée, qui avait des tireurs entraînés, ne pouvait pas intervenir ; création du GSG 9 en 1972 et 1973.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'solidarites-contacts',
    texte:
      'Ministère des Solidarités. (s. d.). Tous les contacts utiles. https://solidarites.gouv.fr/tous-les-contacts-utiles',
    // Lu le 25 décembre 2026 : 119, 3919 et autres numéros d'aide.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'justice-116006',
    texte:
      'Ministère de la Justice. (s. d.). 116 006, le numéro d’aide aux victimes. https://www.justice.gouv.fr/actualites/actualite/116-006',
    // Lu le 25 décembre 2026.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'sante-gouv-suicide',
    texte:
      'Ministère de la Santé. (s. d.). Que faire et à qui s’adresser face à une crise suicidaire ? https://sante.gouv.fr/que-faire-et-qui-sadresser-face-une-crise-suicidaire',
    // Lu le 25 décembre 2026.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'aphp-refus',
    texte:
      'Assistance publique, Hôpitaux de Paris. (s. d.). Le refus de soins : fiche de la direction des affaires juridiques. https://affairesjuridiques.aphp.fr/textes/le-refus-de-soins-fiche-dajdp/telecharger/636569',
    // Lu le 25 décembre 2026.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'riegler-2022',
    texte:
      'Riegler, T. (2022). Schwarzer September. Aus Politik und Zeitgeschichte, 36/2022. Bundeszentrale für politische Bildung. https://www.bpb.de/shop/zeitschriften/apuz/muenchen-1972-2022/512569/schwarzer-september/',
    // Lu (recherche/05) : Septembre noir, couverture du Fatah ; Jeux diffusés en direct (« premiers » non repris), environ 900 millions de spectateurs ; les planificateurs attendaient un succès de propagande ; demandes : prisonniers, deux militants allemands, un avion.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'bpb-2022',
    texte:
      'Bundeszentrale für politische Bildung. (2022). Münchner Olympia-Attentat von 1972. https://www.bpb.de/kurz-knapp/hintergrund-aktuell/512600/muenchner-olympia-attentat-von-1972/',
    // Lu le 18 décembre 2026 : deux membres de l'équipe israélienne tués sur place, neuf otages ; plus de 200 prisonniers réclamés, puis un avion pour Le Caire ; neuf otages israéliens tués à Fürstenfeldbruck, avec cinq des huit assaillants et un policier ; trois assaillants arrêtés, libérés ensuite par un détournement d'avion ; accord de 2022 : 28 millions d'euros.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'bundesregierung-2022',
    texte:
      'Bundesregierung. (2022). Gedenken an die Opfer des Olympia-Attentats von 1972. https://www.bundesregierung.de/breg-de/service/archiv-bundesregierung/jahrestag-oympia-attentat-72-2082112',
    // Lu le 18 décembre 2026 : onze membres de l'équipe israélienne et un policier tués ; en 2022, le président demande pardon pour le manque de protection et de clarification ; la ministre de l'Intérieur dit que des questions sont restées sans réponse trop longtemps (« viel zu lange offengeblieben »), sans parler d'enquêtes lentes ; page relue le 25 décembre 2026 ; commission d'historiens annoncée.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'wolff-2002',
    texte:
      'Wolff, A. (2002, 25 août). When the terror began. Time. https://time.com/archive/6893253/when-the-terror-began',
    // Lu (recherche/05), journalisme : entrée vers 4 h du matin, le 5 septembre ; les mêmes responsables parlaient au chef du commando, décidaient, et certains se sont offerts comme otages ; échéances repoussées ; ruses sans moyens de les tenir.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'welch-blight-1987',
    texte:
      'Welch, D. A., & Blight, J. G. (1987). An introduction to the ExComm transcripts. International Security, 12(3), 5–29. https://www.jstor.org/stable/2538800',
    // Lu (recherche/05) : le 16 octobre, beaucoup de discussion sur une frappe ; le 27, presque personne ne la défend ; Kennedy réunit un comité et s'absente de certaines séances ; réponse surtout à la première lettre ; enregistrements incomplets.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'frus-1962-d96',
    texte:
      'Kennedy, R. F. (1962, 30 octobre). Memorandum from Attorney General Kennedy to Secretary of State Rusk. Foreign Relations of the United States, 1961–1963, vol. XI, document 96. https://history.state.gov/historicaldocuments/frus1961-63v11/d96',
    // Lu le 18 décembre 2026, source primaire : le 27 octobre, les bases doivent partir ; un engagement demandé pour le lendemain ; « pas un ultimatum », un constat ; pas d'invasion en échange ; sur la Turquie, « aucun marché », l'OTAN décidera.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'hershberg-1995',
    texte:
      'Hershberg, J. G. (1995). The Cuban Missile Crisis, 1962: Anatomy of a controversy. Cold War International History Project Bulletin, 5. Reproduit par le National Security Archive. https://nsarchive2.gwu.edu/nsa/cuba_mis_cri/moment.htm',
    // Lu (recherche/05) : une assurance orale sur le retrait des missiles américains de Turquie, hors de l'accord public, longtemps niée ; pression et concession ont joué ensemble.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'sherwin-2012',
    texte:
      'Sherwin, M. J. (2012). Essai sur la crise des missiles de Cuba. Prologue, 44(2). National Archives. https://www.archives.gov/publications/prologue/2012/fall/cuban-missiles.html',
    // Lu (recherche/05) : la chance a joué, un sous-marin près de tirer une torpille nucléaire, un avion abattu sans ordre de Moscou ; les chefs d'état-major voulaient bombarder.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'white-2007',
    texte:
      'White, M. (2007). Robert Kennedy and the Cuban Missile Crisis: A reinterpretation. American Diplomacy. https://americandiplomacy.web.unc.edu/2007/09/robert-kennedy-and-the-cuban-missile-crisis-a-reinterpretation/',
    // Lu (recherche/05) : l'idée de répondre à la première lettre est attribuée à plusieurs conseillers ; la version héroïque est discutée.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'info-gouv-3919',
    texte:
      'Gouvernement français. (2025, 24 novembre). Violences faites aux femmes : quels recours pour les victimes ? info.gouv.fr. https://www.info.gouv.fr/actualite/violences-faites-aux-femmes-quels-recours-pour-les-victimes',
    // Lu le 18 décembre 2026 : le 3919, Violences Femmes Info, numéro national d'écoute et d'orientation des femmes victimes de violences, anonyme et gratuit ; ce n'est pas un numéro d'urgence ; en urgence, appeler les forces de sécurité (le 17). Accessible à toute heure depuis 2021.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'state-historian-cuba',
    texte:
      'Office of the Historian, U.S. Department of State. (s. d.). The Cuban Missile Crisis, October 1962. Milestones in the history of U.S. foreign relations. https://history.state.gov/milestones/1961-1968/cuban-missile-crisis',
    // Lu (recherche/05) : quarantaine navale annoncée le 22 octobre, le mot « blocus » supposant un état de guerre ; deux lettres de Khrouchtchev, la seconde ajoutant la Turquie, réponse à la première ; retrait annoncé le 28 octobre ; ligne directe entre la Maison-Blanche et le Kremlin ensuite. Relu le 18 décembre 2026 : série « Milestones » plus tenue à jour, page encore en ligne.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'nadler-2003',
    texte:
      'Nadler, J., Thompson, L., & Van Boven, L. (2003). Learning negotiation skills: Four models of knowledge creation and transfer. Management Science, 49(4), 529–540. https://doi.org/10.1287/mnsc.49.4.529.14431',
    // Lu (recherche/01 et 06) : en négociation, l'apprentissage vient mieux par analogie et par observation que par la seule expérience.
    type: 'etude',
    niveau: 'B',
    doi: '10.1287/mnsc.49.4.529.14431',
  },
  {
    id: 'kahneman-klein-2009',
    texte:
      'Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. American Psychologist, 64(6), 515–526. https://doi.org/10.1037/a0016755',
    // Résumé lu par PubMed (PMID 19739881) : une intuition d'expert fiable demande un environnement assez prévisible et la possibilité d'en apprendre les régularités ; se sentir sûr n'indique pas qu'on a raison.
    type: 'article',
    niveau: 'C',
    doi: '10.1037/a0016755',
  },
  {
    id: 'curhan-2009',
    texte:
      'Curhan, J. R., Elfenbein, H. A., & Kilduff, G. J. (2009). Getting off on the right foot: Subjective value versus economic value in predicting longitudinal job outcomes from job offer negotiations. Journal of Applied Psychology, 94(2), 524–534. https://doi.org/10.1037/a0013746',
    // Résumé lu par PubMed (PMID 19271806) : enquête suivie sur un an ; le ressenti prédit la satisfaction et l'envie de rester, le gain économique n'a pas d'effet apparent.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/a0013746',
  },
  {
    id: 'curhan-2006',
    texte:
      'Curhan, J. R., Elfenbein, H. A., & Xu, H. (2006). What do people value when they negotiate? Mapping the domain of subjective value in negotiation. Journal of Personality and Social Psychology, 91(3), 493–512. https://doi.org/10.1037/0022-3514.91.3.493',
    // Résumé lu (recherche/01 et version de travail du MIT) : 4 études ; ressenti sur le résultat, sur soi, sur le déroulé, sur la relation.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/0022-3514.91.3.493',
  },
  {
    id: 'schweitzer-2006',
    texte:
      'Schweitzer, M. E., Hershey, J. C., & Bradlow, E. T. (2006). Promises and lies: Restoring violated trust. Organizational Behavior and Human Decision Processes, 101(1), 1–19. https://doi.org/10.1016/j.obhdp.2006.05.005',
    // Résumé lu (université de Pennsylvanie) : une expérience, 262 étudiants, jeu de confiance répété ; la promesse n'accélère que le début ; l'excuse n'a pas d'effet visible.
    type: 'etude',
    niveau: 'C',
    doi: '10.1016/j.obhdp.2006.05.005',
  },
  {
    id: 'murnighan-1999',
    texte:
      'Murnighan, J. K., Babcock, L., Thompson, L., & Pillutla, M. (1999). The information dilemma in negotiations: Effects of experience, incentives, and integrative potential. International Journal of Conflict Management, 10(4), 313–339. https://doi.org/10.1108/eb022828',
    // Résumé lu chez l'éditeur : 2 expériences ; révéler ses préférences coûte en tâche distributive ; les expérimentés font nettement mieux que les novices.
    type: 'etude',
    niveau: 'B',
    doi: '10.1108/eb022828',
  },
  {
    id: 'amit-2020',
    texte:
      'Amit, A. (2020). Value from control: Subjective valuations of negotiations by principals and agents. Negotiation and Conflict Management Research, 13(4), 326–342. https://doi.org/10.1111/ncmr.12171',
    // Résumé lu chez l'éditeur : 4 études en simulation ; représentants plus en contrôle ; renforcer le contrôle en expérience change la valeur ressentie des représentés.
    type: 'etude',
    niveau: 'C',
    doi: '10.1111/ncmr.12171',
  },
  {
    id: 'amanatullah-2008',
    texte:
      'Amanatullah, E. T., Morris, M. W., & Curhan, J. R. (2008). Negotiators who give too much: Unmitigated communion, relational anxieties, and economic costs in distributive and integrative bargaining. Journal of Personality and Social Psychology, 95(3), 723–738. https://doi.org/10.1037/a0012612',
    // Résumé lu par PubMed (PMID 18729705) le 18 décembre 2026 : série d'études, dont des cadres d'entreprise ; la « communion non tempérée » (donner trop pour ne pas abîmer le lien) prédit les concessions ; en négociation distributive, elle baisse le résultat via l'anxiété relationnelle et des seuils plus bas ; en négociation intégrative, quand les deux côtés sont élevés, le gain commun baisse et la satisfaction relationnelle monte.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/a0012612',
  },
  {
    id: 'bonanno-burton-2013',
    texte:
      'Bonanno, G. A., & Burton, C. L. (2013). Regulatory flexibility: An individual differences perspective on coping and emotion regulation. Perspectives on Psychological Science, 8(6), 591–612. https://doi.org/10.1177/1745691613504116',
    // Résumé lu par PubMed (PMID 26173226) le 18 décembre 2026 : revue théorique ; critique de « l'erreur de l'efficacité uniforme » (croire qu'une stratégie est toujours bonne ou mauvaise) ; propose trois composantes de la flexibilité : sensibilité au contexte, répertoire varié de stratégies, réponse au retour obtenu ; limites méthodologiques de chaque composante discutées.
    type: 'article',
    niveau: 'C',
    doi: '10.1177/1745691613504116',
  },
  {
    id: 'klimecki-2014',
    texte:
      'Klimecki, O. M., Leiberg, S., Ricard, M., & Singer, T. (2014). Differential pattern of functional brain plasticity after compassion and empathy training. Social Cognitive and Affective Neuroscience, 9(6), 873–879. https://doi.org/10.1093/scan/nst060',
    // Résumé lu par PubMed (PMID 23576808) et texte intégral le 18 décembre 2026 : 53 femmes (25 entraînées à l'empathie puis à la compassion, 28 en groupe témoin de mémoire), imagerie ; l'entraînement à l'empathie augmente l'affect négatif et l'activité de l'insula et du cingulaire face à des vidéos de souffrance ; l'entraînement à la compassion inverse l'affect négatif et augmente l'affect positif ; ordre fixe ; aucun épuisement mesuré.
    type: 'etude',
    niveau: 'C',
    doi: '10.1093/scan/nst060',
  },
  {
    id: 'lieberman-2011',
    texte:
      'Lieberman, M. D., Inagaki, T. K., Tabibnia, G., & Crockett, M. J. (2011). Subjective responses to emotional stimuli during labeling, reappraisal, and distraction. Emotion, 11(3), 468–480. https://doi.org/10.1037/a0023503',
    // Résumé lu par PubMed (PMID 21534661) le 18 décembre 2026 : quatre études ; nommer son émotion devant des images négatives baisse la détresse déclarée, autant que relire et autant que se distraire ; les personnes croient à tort que nommer ne les aidera pas ; avec des images positives (étude 4), nommer diminue le plaisir.
    type: 'etude',
    niveau: 'C',
    doi: '10.1037/a0023503',
  },
  {
    id: 'speed-2018',
    texte:
      'Speed, B. C., Goldstein, B. L., & Goldfried, M. R. (2018). Assertiveness training: A forgotten evidence-based treatment. Clinical Psychology: Science and Practice, 25(1), Article e12216. https://doi.org/10.1111/cpsp.12216',
    // Lu le 18 décembre 2026 (texte intégral, PDF de l'université) : revue narrative qui défend un entraînement à l'affirmation de soi oublié, utile pour l'anxiété (surtout sociale), la dépression (peu d'essais), l'estime de soi, la vie de couple, certains troubles sévères (résultats mixtes) ; travaux surtout des années 1970 à 1990 ; genre, culture et origine peu étudiés ; la négociation n'est pas traitée.
    type: 'article',
    niveau: 'C',
    doi: '10.1111/cpsp.12216',
  },
  {
    id: 'torre-lieberman-2018',
    texte:
      'Torre, J. B., & Lieberman, M. D. (2018). Putting feelings into words: Affect labeling as implicit emotion regulation. Emotion Review, 10(2), 116–124. https://doi.org/10.1177/1754073917742706',
    // Lu le 18 décembre 2026 (page de l'éditeur, résumé) : revue qui compare l'étiquetage des émotions à la réévaluation (effets sur le vécu, le corps autonome, le cerveau et le comportement) ; les profils d'effets se ressemblent, d'où l'idée d'une régulation implicite.
    type: 'article',
    niveau: 'C',
    doi: '10.1177/1754073917742706',
  },
  {
    id: 'arnsten-2009',
    texte:
      'Arnsten, A. F. T. (2009). Stress signalling pathways that impair prefrontal cortex structure and function. Nature Reviews Neuroscience, 10(6), 410–422. https://doi.org/10.1038/nrn2648',
    // Résumé lu par PubMed (PMID 19455173) le 18 décembre 2026 : revue narrative ; le cortex préfrontal est la région la plus sensible aux effets du stress ; même un stress aigu modéré mais incontrôlable fait perdre vite des capacités préfrontales ; un stress prolongé change l'architecture des dendrites ; voies de signalisation décrites, surtout chez l'animal.
    type: 'article',
    niveau: 'C',
    doi: '10.1038/nrn2648',
  },
  {
    id: 'balban-2023',
    texte:
      'Balban, M. Y., Neri, E., Kogon, M. M., Weed, L., Nouriani, B., Jo, B., Holl, G., Zeitzer, J. M., Spiegel, D., & Huberman, A. D. (2023). Brief structured respiration practices enhance mood and reduce physiological arousal. Cell Reports Medicine, 4(1), Article 100895. https://doi.org/10.1016/j.xcrm.2022.100895',
    // Résumé et texte intégral lus par PubMed Central (PMC9873947) le 18 décembre 2026 : essai randomisé à distance, 108 personnes, 1 mois ; trois respirations de 5 minutes par jour (soupir cyclique, respiration en boîte, hyperventilation cyclique) contre 5 minutes de méditation de pleine conscience ; la respiration améliore plus l'humeur et baisse plus la fréquence respiratoire ; effets les plus nets avec le soupir cyclique, qui allie une double inspiration et une expiration prolongée ; étude exploratoire, enregistrée après coup, pratique non contrôlée à distance.
    type: 'etude',
    niveau: 'C',
    doi: '10.1016/j.xcrm.2022.100895',
  },
  {
    id: 'grossman-2026',
    texte:
      'Grossman, P., Ackland, G. L., Allen, A. M., Berntson, G. G., Booth, L. C., Burghardt, G. M., et al. (2026). Why the polyvagal theory is untenable: An international expert evaluation of the polyvagal theory and commentary upon Porges, S. W. (2025). Clinical Neuropsychiatry, 23(1), 100–112. https://doi.org/10.36131/cnfioritieditore20260110',
    // Résumé lu par PubMed Central le 18 décembre 2026 : le premier auteur a invité 39 experts de la physiologie du nerf vague, de l'évolution et du comportement social des vertébrés ; tous sauf un ont accepté ; ils concluent que les principes majeurs de la théorie polyvagale ne sont pas soutenus par les connaissances actuelles et que la théorie est intenable (arguments neurophysiologiques et évolutifs) ; commentaire d'un article de Porges de 2025.
    type: 'article',
    niveau: 'C',
    doi: '10.36131/cnfioritieditore20260110',
  },
  {
    id: 'birdee-2023',
    texte:
      'Birdee, G., Nelson, K., Wallston, K., Nian, H., Diedrich, A., Paranjape, S., Abraham, R., & Gamboa, A. (2023). Slow breathing for reducing stress: The effect of extending exhale. Complementary Therapies in Medicine, 73, 102937. https://doi.org/10.1016/j.ctim.2023.102937',
    // Résumé lu par PubMed (PMID 36871835) : 100 adultes, 12 semaines ; pas de différence nette entre expiration allongée et expiration égale.
    type: 'etude',
    niveau: 'C',
    doi: '10.1016/j.ctim.2023.102937',
  },
  {
    id: 'campagna-2016',
    texte:
      'Campagna, R. L., Mislin, A. A., Kong, D. T., & Bottom, W. P. (2016). Strategic consequences of emotional misrepresentation in negotiation: The blowback effect. Journal of Applied Psychology, 101(5), 605–624. https://doi.org/10.1037/apl0000072',
    // Résumé lu par PubMed (PMID 26653531) : une colère feinte abîme la confiance et l'application de l'accord.
    type: 'etude',
    niveau: 'B',
    doi: '10.1037/apl0000072',
  },
  {
    id: 'cesario-2020',
    texte:
      'Cesario, J., Johnson, D. J., & Eisthen, H. L. (2020). Your brain is not an onion with a tiny reptile inside. Current Directions in Psychological Science, 29(3), 255–260. https://doi.org/10.1177/0963721420917687',
    // Résumé lu : l'image du cerveau en couches, avec un « cerveau reptilien », est rejetée.
    type: 'article',
    niveau: 'C',
    doi: '10.1177/0963721420917687',
  },
  {
    id: 'levy-gigi-2022',
    texte:
      'Levy-Gigi, E., & Shamay-Tsoory, S. (2022). Affect labeling: The role of timing and intensity. PLOS ONE, 17(12), e0279303. https://doi.org/10.1371/journal.pone.0279303',
    // Résumé lu par PubMed (PMID 36580454) le 18 décembre 2026 : deux expériences en laboratoire ; expérience 1 (63 personnes) : nommer l'émotion devant des images pénibles (choix entre deux étiquettes) baisse la détresse, que ce soit pendant, juste après ou 10 secondes après ; expérience 2 (79 personnes) : nommer baisse la détresse devant des images très pénibles et l'augmente devant des images peu pénibles.
    type: 'etude',
    niveau: 'C',
    doi: '10.1371/journal.pone.0279303',
  },
  {
    id: 'lieberman-2007',
    texte:
      'Lieberman, M. D., Eisenberger, N. I., Crockett, M. J., Tom, S. M., Pfeifer, J. H., & Way, B. M. (2007). Putting feelings into words: Affect labeling disrupts amygdala activity in response to affective stimuli. Psychological Science, 18(5), 421–428. https://doi.org/10.1111/j.1467-9280.2007.01916.x',
    // Résumé lu par PubMed (PMID 17576282) le 18 décembre 2026 : étude d'imagerie ; nommer l'émotion diminue la réponse de l'amygdale et d'autres régions limbiques devant des images émotionnelles négatives, et augmente l'activité du cortex préfrontal ventrolatéral droit ; les deux sont liés via le cortex préfrontal médian. Nombre de personnes non lu dans le résumé.
    type: 'etude',
    niveau: 'C',
    doi: '10.1111/j.1467-9280.2007.01916.x',
  },
  {
    id: 'porges-2026',
    texte:
      'Porges, S. W. (2026). When a critique becomes untenable: A scholarly response to Grossman et al.’s evaluation of polyvagal theory. Clinical Neuropsychiatry, 23(1), 113–128. https://doi.org/10.36131/cnfioritieditore20260111',
    // Résumé lu par PubMed Central le 18 décembre 2026 : réponse de l'auteur de la théorie à Grossman et coll. ; il dit que la critique vise une version déformée, confond neuroanatomie et neurophysiologie et réduit la théorie à des débats de mesure (arythmie sinusale respiratoire) ; les désaccords viendraient de préférences de mesure et de niveaux d'analyse.
    type: 'article',
    niveau: 'C',
    doi: '10.36131/cnfioritieditore20260111',
  },
  {
    id: 'poynter-2025',
    texte:
      'Poynter, M., & Smith Pasqualini, M. (2025). Getting excited about public speaking: A replication. Psychology of Language and Communication, 29(1), 254–265. https://doi.org/10.58734/plc-2025-0011',
    // Réplication directe de l'étude 2 de Brooks (2014). Résumé lu ; effectif non obtenu.
    type: 'etude',
    niveau: 'C',
    doi: '10.58734/plc-2025-0011',
  },
  {
    id: 'kluger-itzchakov-2022',
    texte:
      'Kluger, A. N., & Itzchakov, G. (2022). The power of listening at work. Annual Review of Organizational Psychology and Organizational Behavior, 9(1), 121–146. https://doi.org/10.1146/annurev-orgpsych-012420-091013',
    // Lu le 18 décembre 2026 (Crossref, résumé reformulé) : revue narrative qui propose une théorie de l'écoute par épisodes ; l'écoute est dyadique et bénéficie à l'écoutant comme à l'orateur ; liens avec la performance, le leadership, la qualité de relation et le bien-être ; pas une revue systématique.
    type: 'article',
    niveau: 'C',
    doi: '10.1146/annurev-orgpsych-012420-091013',
  },
  {
    id: 'kluger-malloy-2019',
    texte:
      'Kluger, A. N., & Malloy, T. E. (2019). Question asking as a dyadic behavior. Journal of Personality and Social Psychology, 117(6), 1127–1138. https://doi.org/10.1037/pspi0000156',
    // Résumé lu par PubMed (PMID 31714108) le 18 décembre 2026 : critique de l'étude 3 de Huang et coll. (rencontres rapides) ; modèle des relations sociales : environ un tiers de la variance des questions vient du trait, un tiers du couple ; questions de suivi et questions de changement de sujet très proches ; demander des questions va plutôt avec moins de deuxièmes rendez-vous chez les hommes ; obtenir un deuxième rendez-vous n'égale pas apprécier.
    type: 'article',
    niveau: 'C',
    doi: '10.1037/pspi0000156',
  },
  {
    id: 'lamb-2007',
    texte:
      'Lamb, M. E., Orbach, Y., Hershkowitz, I., Esplin, P. W., & Horowitz, D. (2007). A structured forensic interview protocol improves the quality and informativeness of investigative interviews with children: A review of research using the NICHD Investigative Interview Protocol. Child Abuse & Neglect, 31(11–12), 1201–1231. https://doi.org/10.1016/j.chiabu.2007.03.021',
    // Résumé lu par PubMed (PMID 18023872) le 18 décembre 2026 : revue des recherches sur le protocole d'audition NICHD pour des enfants victimes présumés de maltraitance ; des études contrôlées montrent que la qualité des auditions s'améliore nettement avec le protocole ; aucune autre technique n'a montré un effet comparable ; l'effet vient du protocole entier.
    type: 'article',
    niveau: 'C',
    doi: '10.1016/j.chiabu.2007.03.021',
  },
  {
    id: 'oxburgh-2010',
    texte:
      'Oxburgh, G. E., Myklebust, T., & Grant, T. (2010). The question of question types in police interviews: A review of the literature from a psychological and linguistic perspective. International Journal of Speech, Language and the Law, 17(1), 45–66. https://doi.org/10.1558/ijsll.v17i1.45',
    // Lu le 18 décembre 2026 (page de l'éditeur, résumé) : revue de la littérature psychologique et linguistique sur les types de questions dans les auditions policières d'enfants et d'adultes ; montre que les définitions des types de questions divergent ; le résumé ne donne pas de conclusion sur questions ouvertes contre fermées.
    type: 'article',
    niveau: 'C',
    doi: '10.1558/ijsll.v17i1.45',
  },
  {
    id: 'vecchi-2005',
    texte:
      'Vecchi, G. M., Van Hasselt, V. B., & Romano, S. J. (2005). Crisis (hostage) negotiation: Current strategies and issues in high-risk conflict resolution. Aggression and Violent Behavior, 10(5), 533–551. https://doi.org/10.1016/j.avb.2004.10.001',
    // Lu le 18 décembre 2026 (notice NCJRS, résumé) : revue sur la négociation de crise ; décrit le modèle « Behavioral Change Stairway » du FBI en cinq étapes (écoute active, empathie, lien de confiance, influence, changement de comportement) et le jeu de rôle comme outil d'évaluation et de formation ; pas de test de l'ordre des étapes.
    type: 'article',
    niveau: 'C',
    doi: '10.1016/j.avb.2004.10.001',
  },
  {
    id: 'weger-2014',
    texte:
      'Weger, H., Jr., Castle Bell, G., Minei, E. M., & Robinson, M. C. (2014). The relative effectiveness of active listening in initial interactions. International Journal of Listening, 28(1), 13–31. https://doi.org/10.1080/10904018.2013.813234',
    // Lu le 18 décembre 2026 (texte de l'article) : expérience avec 115 étudiants de premier cycle, qui parlent à des complices formés à l'écoute active, au conseil ou à de simples signes d'écoute ; l'écoute active fait se sentir plus compris que les deux autres ; écoute active et conseil donnent un peu plus de satisfaction et d'attrait social que de simples signes d'écoute, à effets petits ; pas de différence entre écoute active et conseil ; limites : situation artificielle avec un inconnu, échantillon surtout jeune, blanc et féminin.
    type: 'etude',
    niveau: 'C',
    doi: '10.1080/10904018.2013.813234',
  },
  {
    id: 'yeomans-2019',
    texte:
      'Yeomans, M., Brooks, A. W., Huang, K., Minson, J., & Gino, F. (2019). It helps to ask: The cumulative benefits of asking follow-up questions. Journal of Personality and Social Psychology, 117(6), 1139–1144. https://doi.org/10.1037/pspi0000220',
    // Résumé lu par PubMed (PMID 31714109) le 18 décembre 2026 : réponse des auteurs à Kluger et Malloy (2019) ; ils jugent que la critique teste les mauvaises variables, fait des choix d'analyse non valides et déforme leurs résultats ; maintiennent que poser plus de questions, surtout de suivi, augmente l'appréciation ; commentaire, pas une nouvelle étude.
    type: 'article',
    niveau: 'C',
    doi: '10.1037/pspi0000220',
  },

  // D
  {
    id: 'nelson-2009',
    texte:
      'Nelson, T. (2009). A team approach to crisis negotiation [Document de formation]. https://www.cji.edu/wp-content/uploads/2019/04/a-team-approach-to-crisis-negotiation.pdf',
    // Lu (recherche/05) : celui qui parle ne commande pas ; consulter la hiérarchie fait gagner du temps. Avis de praticiens.
    type: 'ouvrage',
    niveau: 'D',
    url: 'https://www.cji.edu/wp-content/uploads/2019/04/a-team-approach-to-crisis-negotiation.pdf',
  },
  {
    id: 'mnookin-1996',
    texte:
      'Mnookin, R. H., Peppet, S. R., & Tulumello, A. S. (1996). The tension between empathy and assertiveness. Negotiation Journal, 12(3), 217–230. https://doi.org/10.1111/j.1571-9979.1996.tb00096.x',
    // Lu le 18 décembre 2026 (notice de la bibliothèque de Harvard Law, résumé) : essai sur l'empathie (montrer qu'on comprend l'autre) et l'affirmation de soi (défendre ses intérêts) ; beaucoup les croient incompatibles, les auteurs suggèrent que les meilleurs négociateurs maîtrisent les deux ; pas de données.
    type: 'article',
    niveau: 'D',
    doi: '10.1111/j.1571-9979.1996.tb00096.x',
  },
  {
    id: 'singer-klimecki-2014',
    texte:
      'Singer, T., & Klimecki, O. M. (2014). Empathy and compassion. Current Biology, 24(18), R875–R878. https://doi.org/10.1016/j.cub.2014.06.054',
    // Résumé lu par PubMed (PMID 25247366) le 18 décembre 2026 : texte de définitions (dossier Current Biology) ; distingue la prise de perspective (inférer ce que l'autre pense) de l'empathie (partager ce qu'il ressent, en gardant la distinction soi-autre) et de la contagion émotionnelle ; la partie sur la compassion n'apparaît pas dans le résumé.
    type: 'article',
    niveau: 'D',
    doi: '10.1016/j.cub.2014.06.054',
  },
  {
    id: 'nordanger-braarud-2014',
    texte:
      'Nordanger, D. Ø., & Braarud, H. C. (2014). Regulering som nøkkelbegrep og toleransevinduet som modell i en ny traumepsykologi. Tidsskrift for Norsk psykologforening. https://www.psykologtidsskriftet.no/asset/article/2014/07/Regulering-som-nokkelbegrep-og-toleransevinduet-som-modell-i-en-ny-traumepsykologi/Regulering-som-nokkelbegrep-og-toleransevinduet-som-modell-i-en-ny-traumepsykologi.pdf',
    // Lu le 18 décembre 2026 (PDF de la revue, résumé anglais) : article théorique en norvégien ; présente la fenêtre de tolérance comme modèle et langage commun des cliniciens pour le traumatisme développemental ; aucune donnée propre ; les auteurs disent que les applications cliniques sont peu testées.
    type: 'article',
    niveau: 'D',
    url: 'https://www.psykologtidsskriftet.no/asset/article/2014/07/Regulering-som-nokkelbegrep-og-toleransevinduet-som-modell-i-en-ny-traumepsykologi/Regulering-som-nokkelbegrep-og-toleransevinduet-som-modell-i-en-ny-traumepsykologi.pdf',
  },
  {
    id: 'fisher-ury-patton-2011',
    texte:
      'Fisher, R., Ury, W., & Patton, B. (2011). Getting to yes: Negotiating agreement without giving in (3rd ed.). Penguin Books. Traduction française : Comment réussir une négociation, Seuil, 2022.',
    // Lu le 18 décembre 2026 dans la traduction française (Seuil, 2022), fournie par l'auteur du guide. Passages vérifiés :
    // ch. 2, écouter et montrer qu'on a compris, s'intéresser d'abord aux préoccupations de l'autre ; ch. 3, intérêts et positions,
    // « Pourquoi ? » se demander à la place de l'autre ou le lui demander sans exiger de justification ; ch. 4, inventer avant de décider,
    // agrandir avant de partager, intérêts communs pris comme objectif commun, différences qui coûtent peu à l'un et rapportent à l'autre,
    // qui décide, faciliter la décision de l'autre, imaginer la critique la plus dure de son camp ; ch. 5, « Comment êtes-vous arrivé à
    // ce chiffre ? » ; ch. 6, seuil non négociable jugé trop rigide, meilleure solution de rechange, signal d'alarme, le pouvoir tient à
    // la solution de rechange, la développer en trois temps (inventer, concrétiser, choisir), excès d'optimisme ; ch. 8, réciprocité,
    // autorité mal définie, clause si un engagement n'est pas tenu, menaces, questions de bonne foi (« contre moi », rendu public).
    // Non trouvé dans l'ouvrage : fixer une date de suivi (conseil retiré de la fiche 13), « toujours en échange » (retiré de la fiche 9).
    // Ouvrage de praticiens : niveau D.
    type: 'ouvrage',
    niveau: 'D',
  },
  {
    id: 'combalbert-mery-2019',
    texte: 'Combalbert, L., & Mery, M. (2019). Negociator. Dunod.',
    // Lu le 18 décembre 2026 dans l'édition numérique Dunod 2019 (ISBN 9782100795154), fournie par l'auteur du guide.
    // Passages vérifiés : ch. 2, séparer le décideur du négociateur, retarder la décision, mandat clair validé par le décideur ;
    // ch. 3, objectif commun partagé, nommé pour engager chaque partie ; ch. 4, décideur réel derrière le décideur affiché,
    // carte des acteurs (alliés, neutres, opposants) ; ch. 5, une contrepartie pour chaque concession, sauf geste exceptionnel annoncé ;
    // ch. 8, reformuler chaque point d'accord, faire préciser un point flou, ne pas répondre à chaud, suspension pour faire valider un point.
    // Non repris : noms de méthodes et d'outils, grilles, chiffres de leurs sondages (fausses positions), faux motifs de suspension,
    // lecture comportementale et détection du mensonge, leur lecture de Munich 1972. Ouvrage de praticiens : niveau D.
    type: 'ouvrage',
    niveau: 'D',
  },
  {
    id: 'combalbert-furtos-mery-2020',
    texte: 'Combalbert, L., Furtos, S., & Mery, M. (2020). Non merci, docteur. Dunod.',
    // Lu le 18 décembre 2026 dans l'édition numérique Dunod 2020 (ISBN 9782100812615), fournie par l'auteur du guide.
    // Passages vérifiés : ch. 2, le consentement libre et éclairé (article L. 1111-4 cité), les croyances du patient prises au sérieux
    // même hors du cadre du médecin, contre-argumenter nourrit le « ping-pong » du refus ; ch. 4, ne pas contre-argumenter, nommer
    // le but commun avec le patient. Non repris : notions issues de l'hypnose (« transe négative »), programme de formation de marque.
    // Ouvrage de praticiens : niveau D.
    type: 'ouvrage',
    niveau: 'D',
  },
  {
    id: 'cnom-consentement',
    texte:
      'Conseil national de l’Ordre des médecins. (2019, 6 mai). Recueillir le consentement de mon patient. https://www.conseil-national.medecin.fr/medecin/exercice/recueillir-consentement-patient',
    // Lu le 18 décembre 2026 : le patient peut refuser des soins, même en mettant sa vie en danger, ou retirer son consentement
    // (article L. 1111-4 du Code de la santé publique) ; si le refus met sa vie en danger, le médecin réexplique, vérifie la
    // compréhension, puis respecte la décision ; exceptions : urgence, mineurs, majeurs protégés. Les soins psychiatriques sans
    // consentement n'y sont pas traités.
    type: 'article',
    niveau: 'D',
  },
  {
    id: 'voss-raz-2016',
    texte:
      'Voss, C., & Raz, T. (2016). Never split the difference: Negotiating as if your life depended on it. Harper Business. Traduction française : Ne coupez jamais la poire en deux.',
    // Ouvrage de praticien, cité comme avis (niveau D). Vérifié le 19 décembre 2026 sur des passages du livre relevés par des lecteurs
    // (Goodreads) et sur des résumés : nommer l'émotion de l'autre (« It seems like… »), venu de la négociation de crise ;
    // « why » jugé accusateur ; préférer les questions en « what » et « how » (« What about this is important to you? »).
    type: 'ouvrage',
    niveau: 'D',
  },
];
