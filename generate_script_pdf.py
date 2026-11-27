"""Générateur du PDF du script oral de soutenance pour Darius Kabore.
Utilise ReportLab pour un rendu soigné et prêt à l'impression.
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_footer(num_pages)
            super().showPage()
        super().save()

    def draw_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#64748B"))
        # Ligne de pied
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(40, 40, A4[0] - 40, 40)
        
        # Texte pied de page
        self.drawString(40, 28, "Darius Kabore · Master 1 Finance d'Entreprise · INSEEC Paris")
        self.drawRightString(A4[0] - 40, 28, f"Page {self._pageNumber} sur {page_count}")
        self.restoreState()

def build_pdf(output_path="Script_Oral_Soutenance_Darius_Kabore.pdf"):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=45,
        bottomMargin=55
    )

    styles = getSampleStyleSheet()

    # Couleurs de la charte
    C_NAVY = colors.HexColor("#0F172A")
    C_BLUE = colors.HexColor("#2563EB")
    C_LIGHT_BLUE = colors.HexColor("#EFF6FF")
    C_BORDER_BLUE = colors.HexColor("#BFDBFE")
    C_TEXT = colors.HexColor("#1E293B")
    C_MUTED = colors.HexColor("#64748B")
    C_GREEN = colors.HexColor("#10B981")

    # Styles typographiques personnalisés
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=C_NAVY,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=C_BLUE,
        spaceAfter=12
    )

    meta_style = ParagraphStyle(
        "MetaText",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=14,
        textColor=C_MUTED,
        spaceAfter=15
    )

    slide_num_style = ParagraphStyle(
        "SlideNum",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=colors.white
    )

    speech_style = ParagraphStyle(
        "SpeechText",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=14.5,
        textColor=C_TEXT
    )

    tip_style = ParagraphStyle(
        "TipText",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=8.5,
        leading=12,
        textColor=C_NAVY
    )

    story = []

    # En-tête document
    story.append(Paragraph("GUIDE DE SOUTENANCE ORALE · SCRIPT MOT À MOT", subtitle_style))
    story.append(Paragraph("Assistant de Suivi Prédictif des Livraisons Fournisseurs", title_style))
    story.append(Paragraph("<b>Auteur :</b> Darius Kabore &nbsp;|&nbsp; <b>Formation :</b> Master 1 Finance d'Entreprise, INSEEC Paris &nbsp;|&nbsp; <b>Durée estimée :</b> 8 à 10 minutes", meta_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#CBD5E1"), spaceBefore=0, spaceAfter=15))

    # Données des 11 diapositives
    slides_data = [
        (
            "Slide 1 : Titre & Introduction",
            "~30 secondes",
            "« Bonjour à tous, membres du jury. Je suis ravi de vous présenter aujourd'hui mon projet de fin d'études : <b>Assistant de suivi prédictif des livraisons fournisseurs</b>.<br/><br/>"
            "Ce projet s'inscrit au carrefour de la finance d'entreprise, de la supply chain et de l'intelligence artificielle appliquée. L'ambition est simple mais stratégique : transformer un processus achats traditionnellement réactif et manuel en un système prédictif, capable d'anticiper les ruptures d'approvisionnement et d'automatiser les décisions opérationnelles. »",
            "Regardez l'ensemble du jury. Posture droite, voix assurée et souriante. Présentez le titre sans lire l'écran."
        ),
        (
            "Slide 2 : Contexte & Problématique Métier",
            "~1 minute",
            "« Pour bien comprendre la genèse de ce projet, partons du terrain. Dans la grande majorité des PME et ETI, le suivi des commandes fournisseurs repose encore sur un triptyque fragile : des exports Excel volumineux, des échanges d'emails éparpillés et des relances faites au coup par coup.<br/><br/>"
            "La conséquence majeure est qu'un retard de livraison n'est découvert qu'au jour J, au moment où la marchandise n'arrive pas à quai. En finance et en gestion de production, ce retard brutal a un coût direct :<br/>"
            "<b>1. Des ruptures de stock</b> qui arrêtent des lignes de fabrication ou retardent des livraisons clients.<br/>"
            "<b>2. Des surcoûts d'urgence considérables</b> en fret express de dernière minute.<br/>"
            "<b>3. Et une dégradation directe du Besoin en Fonds de Roulement</b>, parce que l'entreprise est contrainte d'immobiliser de la trésorerie dans des stocks de sécurité pléthoriques pour se protéger.<br/><br/>"
            "L'opportunité était donc évidente : exploiter l'historique des commandes pour anticiper le risque bien avant la date promise. »",
            "Insistez bien sur le lien entre les retards logistiques et le coût financier (Cash & BFR) : c'est le cœur de votre formation Finance d'Entreprise."
        ),
        (
            "Slide 3 : Méthodologie Scientifique — Le Cadre X / Y / Z",
            "~45 secondes",
            "« Pour donner une rigueur académique et scientifique à cette démarche, j'ai formalisé le projet autour du triptyque méthodologique <b>X / Y / Z</b> :<br/><br/>"
            "• <b>X — Ce que nous mettons en place :</b> un assistant logiciel complet combinant un pipeline de données, un modèle de Machine Learning supervisé et un moteur de prescription d'actions.<br/>"
            "• <b>Y — Ce que nous mesurons :</b> des indicateurs de performance tangibles, notamment le délai d'anticipation du retard (en jours), le taux de détection des vrais retards, et le garde-fou indispensable : le taux de fausses alertes.<br/>"
            "• <b>Z — Comparé à quoi :</b> nous comparons systématiquement l'IA à la pratique actuelle, modélisée sous la forme d'une Baseline déterministe (la règle empirique souvent utilisée en entreprise : alerter si le retard moyen dépasse 2 jours ou si la commande n'est pas confirmée à J-3). »",
            "Montrez les 3 cartes X, Y, Z à l'écran. C'est l'armature académique de votre mémoire."
        ),
        (
            "Slide 4 : Architecture Globale en 4 Étapes",
            "~45 secondes",
            "« Pour concrétiser cette solution, j'ai conçu une architecture logicielle modulaire en <b>4 étapes séquentielles</b> :<br/><br/>"
            "<b>1. D'abord, le Pipeline ETL</b>, chargé d'ingérer, nettoyer et harmoniser les flux bruts de l'ERP.<br/>"
            "<b>2. Ensuite, le Feature Store</b>, qui extrait la mémoire logistique de l'entreprise et dresse le profil de fiabilité de chaque fournisseur.<br/>"
            "<b>3. En troisième étape, le Moteur d'IA</b>, qui calcule la probabilité de retard et exécute le benchmark scientifique.<br/>"
            "<b>4. Enfin, le Moteur Prescriptif</b>, qui traduit chaque alerte en action concrète et alimente une application Web interactive pour les acheteurs.<br/><br/>"
            "Regardons en détail comment fonctionne chacune de ces étapes. »",
            "Faites un geste balayant les 4 blocs de gauche à droite pour montrer le flux fluide de la donnée vers l'action."
        ),
        (
            "Slide 5 : Étape 1 — Nettoyage & Harmonisation des Données",
            "~1 minute",
            "« La première étape relève du Data Engineering. Dans la réalité des entreprises, les données ERP sont souvent bruitées.<br/><br/>"
            "Notre pipeline Python charge les données brutes (ici 715 lignes simulées sur un historique de 12 mois) et applique plusieurs contrôles stricts :<br/>"
            "• Un <b>dédoublonnage systématique</b> sur l'identifiant de commande, qui a permis de purger 15 doublons.<br/>"
            "• Une <b>standardisation temporelle au format ISO</b>, en vérifiant la cohérence physique : la date de livraison promise doit être postérieure à la date de commande.<br/>"
            "• Une <b>harmonisation des raisons sociales</b>, qui rattache les variantes textuelles comme 'Acme SAS' ou 'ACME Ltd' sous un identifiant maître unique.<br/>"
            "• Et enfin, le calcul factuel des retards réels (delay_days et is_late).<br/><br/>"
            "En sortie, le jeu est partitionné rigoureusement : <b>634 commandes closes</b> pour entraîner nos modèles, et <b>66 commandes ouvertes</b> en cours de traitement sur lesquelles nous allons devoir prédire le risque. »",
            "Pointez du doigt les chiffres clés affichés à droite : 715 bruts -> 15 purgés -> 634 historiques et 66 ouvertes."
        ),
        (
            "Slide 6 : Étape 2 — Feature Store & Scorecard Fournisseurs",
            "~1 minute",
            "« La deuxième étape construit les variables explicatives nécessaires à l'algorithme.<br/><br/>"
            "Sur la droite de la slide, vous voyez la capture d'écran directe de notre scorecard consolidée. Sur nos 5 fournisseurs types, des contrastes nets apparaissent :<br/>"
            "• Des partenaires d'excellence comme <b>Acme Components</b>, affichant 92,1 % de taux de service OTD.<br/>"
            "• Jusqu'à des fournisseurs très dégradés comme <b>Apex Electronics</b>, avec 42,3 % d'OTD et plus de 6 jours de retard moyen constaté.<br/><br/>"
            "Mais l'innovation méthodologique clé ici réside dans ce que nous avons appelé le <b>Ratio de compression du délai (Lead Time Ratio)</b> : nous comparons le délai accordé par l'acheteur au délai réel habituel du fournisseur. Si un acheteur impose 15 jours à un fournisseur qui met historiquement 25 jours pour fabriquer, le ratio tombe à 0,6x. Le modèle intègre immédiatement cette tension comme un facteur de risque majeur. »",
            "Mettez en avant le 'Lead Time Ratio' : c'est un apport technique fort qui montre que l'IA ne regarde pas juste le passé, mais la tension actuelle."
        ),
        (
            "Slide 7 : Étape 3 — Le Benchmark Scientifique v0 vs v1",
            "~1 minute 15",
            "« Nous arrivons au cœur scientifique de ce mémoire : que vaut réellement l'Intelligence Artificielle face à une règle métier classique ?<br/><br/>"
            "Pour y répondre, nous avons soumis les deux approches au même jeu de test indépendant. Les résultats chiffrés que vous voyez à l'écran sont sans appel :<br/>"
            "<b>1. La suppression des fausses alertes :</b> la règle simple v0 générait un taux de fausses alertes de <b>100 %</b> sur ce jeu. Elle alertait sur tout, provoquant la 'fatigue décisionnelle' chez l'acheteur qui finit par ignorer les alertes. Notre modèle de Machine Learning Random Forest divise ce bruit par trois, ramenant les faux positifs à <b>33 %</b>, soit un gain de <b>-66,7 points</b>.<br/>"
            "<b>2. Le gain d'anticipation :</b> alors que la règle manuelle n'alerte qu'à 8 jours de l'échéance, l'IA détecte le risque moyen <b>17,6 jours avant la date promise</b>. C'est un gain net de <b>plus de 9 jours de visibilité supplémentaire</b>.<br/><br/>"
            "L'acheteur ne subit plus l'urgence : il dispose de plus de deux semaines pour réagir sereinement. »",
            "C'est LE moment clé de votre soutenance. Ralentissez votre débit, appuyez sur chaque chiffre : -66.7% de fausses alertes, +9.4 jours d'anticipation."
        ),
        (
            "Slide 8 : Étape 4 — Le Cockpit Opérationnel & les Prescriptions",
            "~1 minute",
            "« Un modèle d'IA ne crée de la valeur en entreprise que s'il débouche sur une action opérationnelle immédiate.<br/><br/>"
            "Dans cette quatrième étape, le système calcule un <b>Score d'Urgence Pondéré</b> en croisant la probabilité de retard, la criticité industrielle de la pièce et l'enjeu financier en euros.<br/><br/>"
            "Sur nos 66 commandes en cours, l'algorithme classe instantanément :<br/>"
            "• 24 commandes en flux vert nominal.<br/>"
            "• 28 en surveillance modérée.<br/>"
            "• Et 14 commandes critiques en <b>Risque Élevé (Rouge)</b>.<br/><br/>"
            "Comme vous le voyez sur la capture du cockpit, pour chaque commande critique, l'outil ne se contente pas d'afficher une alerte rouge : il rédige automatiquement l'email de relance personnalisé avec toutes les références, et il suggère immédiatement un <b>fournisseur alternatif qualifié</b> (ici Acme Components) pour sécuriser l'approvisionnement en cas de défaillance. »",
            "Montrez bien la capture d'écran du cockpit : la liste des commandes, le badge rouge et le modèle d'email pré-rempli à droite."
        ),
        (
            "Slide 9 : Le Simulateur Prédictif IA (« What-If Analysis »)",
            "~45 secondes",
            "« Pour aller encore plus loin dans l'aide à la décision, nous avons intégré un module d'analyse prospective : le <b>Simulateur 'What-If'</b>.<br/><br/>"
            "Il permet à l'acheteur de tester une commande <i>avant même d'envoyer le bon de commande</i>.<br/><br/>"
            "L'acheteur sélectionne un fournisseur, un volume et un délai envisagé. En une fraction de seconde, le modèle prédictif interroge ses arbres de décision et renvoie le diagnostic : si le délai est jugé intenable, l'acheteur est averti avant signature, ce qui lui permet de renégocier les conditions ou de répartir les volumes entre plusieurs sources. »",
            "Expliquez que c'est un outil d'aide à la négociation préventive, pas seulement de surveillance a posteriori."
        ),
        (
            "Slide 10 : Impact Financier & Retour sur Investissement",
            "~1 minute",
            "« En tant qu'étudiant en Finance d'Entreprise, j'ai souhaité chiffrer l'impact de cette solution sur la performance financière globale de l'entreprise :<br/><br/>"
            "<b>1. Sur le BFR et la trésorerie :</b> une visibilité accrue à 17 jours permet d'abaisser les niveaux de stocks de sécurité sans dégrader le taux de service client. C'est du cash directement libéré.<br/>"
            "<b>2. Sur les coûts opérationnels :</b> en évitant les retards surprises, l'entreprise supprime les pénalités contractuelles de retard et élimine les surcoûts de transports express en urgence.<br/>"
            "<b>3. Sur la productivité :</b> l'automatisation du dédoublonnage et la génération en 1 clic des relances fait gagner 4 à 6 heures par semaine à chaque acheteur, qui peut se consacrer à la négociation stratégique plutôt qu'à la saisie manuelle. »",
            "Soulignez le ROI à 3 niveaux : Cash/BFR, Coûts directs (fret/pénalités), et Gain de temps des équipes."
        ),
        (
            "Slide 11 : Conclusion & Perspectives",
            "~45 secondes",
            "« Pour conclure, ce projet démontre qu'un système d'IA appliqué à des données achats courantes apporte un gain mesurable, scientifiquement prouvé et financièrement rentable.<br/><br/>"
            "Le projet n'est pas un simple concept théorique : l'intégralité du code source, des tests unitaires et de la documentation est déployée publiquement sur GitHub.<br/><br/>"
            "En termes de perspectives, la prochaine étape consistera à connecter ce moteur directement via API aux ERP de production (comme SAP ou Cegid) et à intégrer des données exogènes comme les perturbations météo ou les grèves de transporteurs.<br/><br/>"
            "Je vous remercie pour votre attention et je me tiens à votre entière disposition pour répondre à vos questions et vous présenter la démonstration interactive en direct. »",
            "Terminez avec le sourire, tournez-vous vers le jury, et soyez prêt à basculer sur l'application Web Streamlit pour la démo si demandé !"
        )
    ]

    for title, timing, speech, tip in slides_data:
        # En-tête de la slide (Bannière bleue)
        header_table = Table(
            [[Paragraph(f"<b>{title.upper()}</b>", slide_num_style), Paragraph(f"<b>Durée conseillée : {timing}</b>", slide_num_style)]],
            colWidths=[365, 150]
        )
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), C_NAVY),
            ('PADDING', (0, 0), (-1, -1), 6),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (1, 0), (1, 0), 'RIGHT')
        ]))

        # Contenu du discours
        speech_p = Paragraph(speech, speech_style)
        speech_table = Table([[speech_p]], colWidths=[515])
        speech_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), C_LIGHT_BLUE),
            ('BOX', (0, 0), (-1, -1), 1, C_BORDER_BLUE),
            ('PADDING', (0, 0), (-1, -1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'TOP')
        ]))

        # Astuce & Gestuelle
        tip_p = Paragraph(f"💡 <b>Conseil Orateur & Gestuelle :</b> {tip}", tip_style)
        tip_table = Table([[tip_p]], colWidths=[515])
        tip_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FEF3C7")), # Jaune très doux
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#FDE68A")),
            ('PADDING', (0, 0), (-1, -1), 6),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
        ]))

        block = [
            header_table,
            Spacer(1, 4),
            speech_table,
            Spacer(1, 4),
            tip_table,
            Spacer(1, 14)
        ]

        story.append(KeepTogether(block))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[SUCCÈS] Document PDF généré : {output_path}")
    return output_path

if __name__ == "__main__":
    build_pdf()
