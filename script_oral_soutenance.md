# Script Oral pour la Soutenance (Mot à Mot)
## Assistant de Suivi Prédictif des Livraisons Fournisseurs
**Darius Kabore · Master 1 Finance d'Entreprise, INSEEC Paris**

---

### Slide 1 : Titre & Introduction (~30 secondes)
> **Ce que vous dites :**  
> « Bonjour à tous, membres du jury. Je suis ravi de vous présenter aujourd'hui mon projet de fin d'études intitulé : **Assistant de suivi prédictif des livraisons fournisseurs**.  
> Ce projet s'inscrit au carrefour de la finance d'entreprise, de la supply chain et de l'intelligence artificielle appliquée. L'ambition est simple mais stratégique : transformer un processus achats traditionnellement réactif et manuel en un système prédictif, capable d'anticiper les ruptures d'approvisionnement et d'automatiser les décisions opérationnelles. »

---

### Slide 2 : Contexte & Problématique Métier (~1 minute)
> **Ce que vous dites :**  
> « Pour bien comprendre la genèse de ce projet, partons du terrain. Dans la grande majorité des PME et ETI, le suivi des commandes fournisseurs repose encore sur un triptyque fragile : des exports Excel volumineux, des échanges d'emails éparpillés et des relances faites au coup par coup.  
> La conséquence majeure est qu'un retard de livraison n'est découvert qu'au jour J, au moment où la marchandise n'arrive pas à quai. En finance et en gestion de production, ce retard brutal a un coût direct :  
> 1. Des ruptures de stock qui arrêtent des lignes de fabrication ou retardent des livraisons clients.  
> 2. Des surcoûts d'urgence considérables en fret express.  
> 3. Et une dégradation directe du Besoin en Fonds de Roulement, parce que l'entreprise est contrainte d'immobiliser de la trésorerie dans des stocks de sécurité pléthoriques pour se protéger.  
> L'opportunité était donc évidente : exploiter l'historique des commandes pour anticiper le risque bien avant la date promise. »

---

### Slide 3 : Méthodologie Scientifique — Le Cadre X / Y / Z (~45 secondes)
> **Ce que vous dites :**  
> « Pour donner une rigueur académique et scientifique à cette démarche, j'ai formalisé le projet autour du triptyque méthodologique **X / Y / Z** :  
> - **X — Ce que nous mettons en place :** un assistant logiciel complet combinant un pipeline de données, un modèle de Machine Learning supervisé et un moteur de prescription d'actions.  
> - **Y — Ce que nous mesurons :** des indicateurs de performance tangibles, notamment le délai d'anticipation du retard (en jours), le taux de détection des vrais retards, et le garde-fou indispensable : le taux de fausses alertes.  
> - **Z — Comparé à quoi :** nous comparons systématiquement l'IA à la pratique actuelle, modélisée sous la forme d'une Baseline déterministe (la règle empirique souvent utilisée en entreprise : alerter si le retard moyen dépasse 2 jours ou si la commande n'est pas confirmée à J-3). »

---

### Slide 4 : Architecture Globale en 4 Étapes (~45 secondes)
> **Ce que vous dites :**  
> « Pour concrétiser cette solution, j'ai conçu une architecture logicielle modulaire en **4 étapes séquentielles** :  
> 1. D'abord, le **Pipeline ETL**, chargé d'ingérer, nettoyer et harmoniser les flux bruts de l'ERP.  
> 2. Ensuite, le **Feature Store**, qui extrait la mémoire logistique de l'entreprise et dresse le profil de fiabilité de chaque fournisseur.  
> 3. En troisième étape, le **Moteur d'IA**, qui calcule la probabilité de retard et exécute le benchmark scientifique.  
> 4. Enfin, le **Moteur Prescriptif**, qui traduit chaque alerte en action concrète et alimente une application Web interactive pour les acheteurs.  
> Regardons en détail comment fonctionne chacune de ces étapes. »

---

### Slide 5 : Étape 1 — Nettoyage & Harmonisation des Données (~1 minute)
> **Ce que vous dites :**  
> « La première étape relève du Data Engineering. Dans la réalité des entreprises, les données ERP sont souvent bruitées.  
> Notre pipeline Python charge les données brutes (ici 715 lignes simulées sur un historique de 12 mois) et applique plusieurs contrôles stricts :  
> - Un **dédoublonnage systématique** sur l'identifiant de commande, qui a permis de purger 15 doublons.  
> - Une **standardisation temporelle au format ISO**, en vérifiant la cohérence physique : la date de livraison promise doit être postérieure à la date de commande.  
> - Une **harmonisation des raisons sociales**, qui rattache les variantes textuelles comme "Acme SAS" ou "ACME Ltd" sous un identifiant maître unique.  
> - Et enfin, le calcul factuel des retards réels (`delay_days` et `is_late`).  
> En sortie, le jeu est partitionné rigoureusement : **634 commandes closes** pour entraîner nos modèles, et **66 commandes ouvertes** en cours de traitement sur lesquelles nous allons devoir prédire le risque. »

---

### Slide 6 : Étape 2 — Feature Store & Scorecard Fournisseurs (~1 minute)
> **Ce que vous dites :**  
> « La deuxième étape construit les variables explicatives nécessaires à l'algorithme.  
> Sur la droite de la slide, vous voyez la capture d'écran directe de notre scorecard consolidée. Sur nos 5 fournisseurs types, des contrastes nets apparaissent :  
> - Des partenaires d'excellence comme **Acme Components**, affichant 92,1 % de taux de service OTD.  
> - Jusqu'à des fournisseurs très dégradés comme **Apex Electronics**, avec 42,3 % d'OTD et plus de 6 jours de retard moyen constaté.  
> Mais l'innovation méthodologique clé ici réside dans ce que nous avons appelé le **Ratio de compression du délai (Lead Time Ratio)** : nous comparons le délai accordé par l'acheteur au délai réel habituel du fournisseur. Si un acheteur impose 15 jours à un fournisseur qui met historiquement 25 jours pour fabriquer, le ratio tombe à 0,6x. Le modèle intègre immédiatement cette tension comme un facteur de risque majeur. »

---

### Slide 7 : Étape 3 — Le Benchmark Scientifique v0 vs v1 (~1 minute 15)
> **Ce que vous dites :**  
> *(Insister sur cette slide, c'est le résultat phare du mémoire)*  
> « Nous arrivons au cœur scientifique de ce mémoire : que vaut réellement l'Intelligence Artificielle face à une règle métier classique ?  
> Pour y répondre, nous avons soumis les deux approches au même jeu de test indépendant. Les résultats chiffrés que vous voyez à l'écran sont sans appel :  
> 1. **La suppression des fausses alertes :** la règle simple v0 générait un taux de fausses alertes de **100 %** sur ce jeu. Elle alertait sur tout, provoquant ce que l'on appelle la *fatigue décisionnelle* chez l'acheteur qui finit par ignorer les alertes. Notre modèle de Machine Learning Random Forest divise ce bruit par trois, ramenant les faux positifs à **33 %**, soit un gain de **-66,7 points**.  
> 2. **Le gain d'anticipation :** alors que la règle manuelle n'alerte qu'à 8 jours de l'échéance, l'IA détecte le risque moyen **17,6 jours avant la date promise**. C'est un gain net de **plus de 9 jours de visibilité supplémentaire**.  
> L'acheteur ne subit plus l'urgence : il dispose de plus de deux semaines pour réagir sereinement. »

---

### Slide 8 : Étape 4 — Le Cockpit Opérationnel & les Prescriptions (~1 minute)
> **Ce que vous dites :**  
> « Un modèle d'IA ne crée de la valeur en entreprise que s'il débouche sur une action opérationnelle immédiate.  
> Dans cette quatrième étape, le système calcule un **Score d'Urgence Pondéré** en croisant la probabilité de retard, la criticité industrielle de la pièce et l'enjeu financier en euros.  
> Sur nos 66 commandes en cours, l'algorithme classe instantanément :  
> - 24 commandes en flux vert nominal.  
> - 28 en surveillance modérée.  
> - Et 14 commandes critiques en **Risque Élevé (Rouge)**.  
> Comme vous le voyez sur la capture du cockpit, pour chaque commande critique, l'outil ne se contente pas d'afficher une alerte rouge : il rédige automatiquement l'email de relance personnalisé avec toutes les références, et il suggère immédiatement un **fournisseur alternatif qualifié** (ici Acme Components) pour sécuriser l'approvisionnement en cas de défaillance. »

---

### Slide 9 : Le Simulateur Prédictif IA (« What-If Analysis ») (~45 secondes)
> **Ce que vous dites :**  
> « Pour aller encore plus loin dans l'aide à la décision, nous avons intégré un module d'analyse prospective : le **Simulateur "What-If"**.  
> Il permet à l'acheteur de tester une commande *avant même d'envoyer le bon de commande*.  
> L'acheteur sélectionne un fournisseur, un volume et un délai envisagé. En une fraction de seconde, le modèle prédictif interroge ses arbres de décision et renvoie le diagnostic : si le délai est jugé intenable, l'acheteur est averti avant signature, ce qui lui permet de renégocier les conditions ou de répartir les volumes entre plusieurs sources. »

---

### Slide 10 : Impact Financier & Retour sur Investissement (~1 minute)
> **Ce que vous dites :**  
> « En tant qu'étudiant en Finance d'Entreprise, j'ai souhaité chiffrer l'impact de cette solution sur la performance financière globale de l'entreprise :  
> 1. **Sur le BFR et la trésorerie :** une visibilité accrue à 17 jours permet d'abaisser les niveaux de stocks de sécurité sans dégrader le taux de service client. C'est du cash directement libéré.  
> 2. **Sur les coûts opérationnels :** en évitant les retards surprises, l'entreprise supprime les pénalités contractuelles de retard et élimine les surcoûts de transports express en urgence.  
> 3. **Sur la productivité :** l'automatisation du dédoublonnage et la génération en 1 clic des relances fait gagner 4 à 6 heures par semaine à chaque acheteur, qui peut se consacrer à la négociation stratégique plutôt qu'à la saisie manuelle. »

---

### Slide 11 : Conclusion & Perspectives (~45 secondes)
> **Ce que vous dites :**  
> « Pour conclure, ce projet démontre qu'un système d'IA appliqué à des données achats courantes apporte un gain mesurable, scientifiquement prouvé et financièrement rentable.  
> Le projet n'est pas un simple concept théorique : l'intégralité du code source, des tests unitaires et de la documentation est déployée publiquement sur GitHub.  
> En termes de perspectives, la prochaine étape consistera à connecter ce moteur directement via API aux ERP de production (comme SAP ou Cegid) et à intégrer des données exogènes comme les perturbations météo ou les grèves de transporteurs.  
> Je vous remercie pour votre attention et je me tiens à votre entière disposition pour répondre à vos questions et vous présenter la démonstration interactive en direct. »
