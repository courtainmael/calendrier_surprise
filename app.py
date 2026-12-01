import os
from datetime import date
import unicodedata
import streamlit as st

# 1. Configuration de la page
st.set_page_config(
    page_title="Les 24 Boîtes",
    page_icon="🎁",
    layout="wide"
)

# 2. Style des boîtes roses
st.markdown("""
    <style>
    .block-container { padding-top: 2rem; }
    h1 { text-align: center; margin-bottom: 0.3rem; }
    .sous-titre { text-align: center; opacity: 0.75; margin-bottom: 2rem; font-size: 1.1rem; }

    [data-testid="stVerticalBlockBorderWrapper"],
    div:has(> div > .boite-rose)[style*="border"] {
        background-color: rgba(255, 105, 180, 0.15) !important;
        border: 2px solid #ff69b4 !important;
        border-radius: 15px !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Code couleur par difficulté
STYLES_DIFFICULTE = {
    "★": {"couleur": "#22c55e", "fond": "rgba(34, 197, 94, 0.15)", "bordure": "rgba(34, 197, 94, 0.5)"},          # Vert
    "★★": {"couleur": "#3b82f6", "fond": "rgba(59, 130, 246, 0.15)", "bordure": "rgba(59, 130, 246, 0.5)"},       # Bleu
    "★★★": {"couleur": "#f97316", "fond": "rgba(249, 115, 22, 0.15)", "bordure": "rgba(249, 115, 22, 0.5)"},     # Orange
    "★★★★": {"couleur": "#ef4444", "fond": "rgba(239, 68, 68, 0.15)", "bordure": "rgba(239, 68, 68, 0.5)"},      # Rouge
    "★★★★★": {"couleur": "#a855f7", "fond": "rgba(168, 85, 247, 0.15)", "bordure": "rgba(168, 85, 247, 0.5)"}   # Violet
}

# 4. Mémoire des boîtes ouvertes et des indices révélés
if "debloquees" not in st.session_state:
    st.session_state.debloquees = set()
if "indices_reveles" not in st.session_state:
    st.session_state.indices_reveles = set()

def normaliser(texte: str) -> str:
    texte = texte.strip().lower().replace("’", "'")
    return "".join(
        c for c in unicodedata.normalize("NFD", texte)
        if unicodedata.category(c) != "Mn"
    )

# 5. Les 24 boîtes
BOITES = [
    {
        "id": 1,
        "difficulte": "★",
        "mdp": ["magnifique", "éblouissante"],
        "indice": "J'ai braqué la fabrique national de l'amour",
        "titre": "Deslumbrante — Éblouissante",
        "langue": "Espagnol",
        "definition": "Qui brille d'un éclat irrésistible : une beauté et une prestance si rayonnantes qu'elles captent immédiatement tous les regards.",
        "recompense": "🎁 Un épisode de la casa !"
    },
    {
        "id": 2,
        "difficulte": "★★",
        "mdp": ["joyeuse", "joyeux"],
        "indice": "Tu l'es encore plus avec les fêtes",
        "titre": "Livsglad — Joyeuse",
        "langue": "Norvégien",
        "definition": "Mot-valise de « liv » (vie) et « glad » (heureuse) : une joie de vivre profonde, lumineuse et communicative.",
        "recompense": "🎁 Un massage de la tête",
        "photo" : "breakdance.jpg"
    },
    {
        "id": 3,
        "difficulte": "★★★",
        "mdp": ["à l'écoute", "a l'ecoute", "écoute"],
        "indice": "L'expression cache deux alphabets, le pays en cache un troisième",
        "titre": "思いやりがある — À l’écoute",
        "langue": "Japonais",
        "definition": "L'empathie intuitive : savoir écouter les non-dits, deviner les besoins de l'autre et agir avec prévenance.",
        "recompense": "🎁 1 bisous",
        "photo" : "ferme.jpg"
    },
    {
        "id": 4,
        "difficulte": "★★★★",
        "mdp": ["rêveuse", "reveuse"],
        "indice":"Toutes les nuits !!!",
        "titre": "Мечтательная — Rêveuse",
        "langue": "Russe",
        "definition": "Porte une aura poétique et romantique très admirée, liée à la profondeur de l'âme et à l'imagination.",
        "recompense": "🎁 Gros câlin !! ",
        "photo" : "meditation.jpg"
    },
    {
        "id": 5,
        "difficulte": "★★★★★",
        "mdp": ["petite", "petit"],
        "indice": "T'as pas trouvé ??? Ma due beniget",
        "titre": "Bihanig — Petite",
        "langue": "Breton",
        "definition": "Le suffixe « -ig » est un diminutif affectueux qui enveloppe le mot d'une grande tendresse.",
        "recompense": "🎁 Bon pour un date sur la plage à BlonBlon ",
        "photo" : "plage.jpg"
    },
    {
        "id": 6,
        "difficulte": "★",
        "mdp": ["propre sur soi"],
        "indice": "Expression en trois mots, voisin de Tom",
        "titre": "Gepflegt — Propre sur soi",
        "langue": "Allemand",
        "definition": "Désigne une personne soignée, tirée à quatre épingles, dont l'allure et les manières inspirent le respect.",
        "recompense": "🎁 Séance bateau moteur natation... ",
        "photo" : "jedi.jpg"
    },
    {
        "id": 7,
        "difficulte": "★★★★",
        "mdp": ["souriante"],
        "indice": "Je l'adore chez toi!! le pays est aussi un état des USA",
        "titre": "მომღიმარი — Souriante",
        "langue": "Géorgien",
        "definition": "Reflète l'hospitalité géorgienne : un sourire franc, accueillant et lumineux qui met tout le monde à l'aise.",
        "recompense": "🎁 Bon pour des burgers fait maison"
    },
    {
        "id": 8,
        "difficulte": "★★★",
        "mdp": ["mignonne", "mignon"],
        "indice": "Me donne envie de te croquer comme Dali",
        "titre": "귀엽다 — Mignonne",
        "langue": "Coréen",
        "definition": "Valorise un charme expressif, attachant et pétillant qui donne immédiatement envie de sourire.",
        "recompense": "🎁 Bon pour un date raclette ",
        "photo" : "meme_chat.jpg"
    },
    {
        "id": 9,
        "difficulte": "★★",
        "mdp": ["tenace"],
        "indice": "On est au Moyenne-Âge pour demander ça !?",
        "titre": "Има инат — Tenace",
        "langue": "Serbe",
        "definition": "Une détermination fière et indomptable : plus on dit qu'un objectif est impossible, plus on redouble d'efforts.",
        "recompense": "🎁 10 bisous",
        "photo" : "gymnaste.jpg"
    },
    {
        "id": 10,
        "difficulte": "★",
        "mdp": ["qui sent bon", "qui sens bon"],
        "indice": "Réponse en trois mot, c'est une vrai langue!!",
        "titre": "Ou ka santi bon — Qui sent bon",
        "langue": "Créole antillais",
        "definition": "Expression directe et chaleureuse associée au fait d'être douce et agréable à côtoyer.",
        "recompense": "🎁 Cliquer pour obtenir votre lutin : ",
        "photo" : "photo_lutin.jpg"
    },
    {
        "id": 11,
        "difficulte": "★★★★",
        "mdp": ["sensible"],
        "indice": "Tu crois peut-être que c'est un défaut, mais c'est sans aucun doute ta plus grande qualité",
        "titre": "Tinh tế — Sensible",
        "langue": "Vietnamien",
        "definition": "Salue une sensibilité fine, une subtilité émotionnelle et la capacité de percevoir les moindres nuances.",
        "recompense": "🎁 Massage des pieds"
    },
    {
        "id": 12,
        "difficulte": "★★★★",
        "mdp": ["amoureuse"],
        "indice": "Parce que tu penses à moi tous les jours, haha !!",
        "titre": "مُتَيَّمَة — Amoureuse",
        "langue": "Arabe",
        "definition": "L'un des degrés les plus forts de l'amour en arabe : un cœur entièrement conquis, passionné et dévoué.",
        "recompense": "🎁 Bon pour une séance pate Fimo",
        "photo" : "fimo.jpg"
    },
    {
        "id": 13,
        "difficulte": "★",
        "mdp": ["hilarante"],
        "indice": "l'amour ne va pas sans l'...... (ça rime hihi)",
        "titre": "Side-splitting — Hilarante",
        "langue": "Anglais",
        "definition": "Littéralement « à se fendre les côtes » : un humour irrésistible qui provoque des fous rires.",
        "recompense": "🎁 Bon pour des cookies",
        "photo" : "farine.jpg"
    },
    {
        "id": 14,
        "difficulte": "★★★★",
        "mdp": ["surexcitée", "surexcité"],
        "indice": "Une de mes Alice préférés ! (Ils sont presque 300 millions dans ce pays) ",
        "titre": "Heboh — Surexcitée",
        "langue": "Indonésien",
        "definition": "Terme affectueux désignant une personne pleine d'entrain et contagieusement enthousiaste qui met l'ambiance.",
        "recompense": "🎁 Massage pour le dos"
    },
    {   "id": 15,
        "difficulte": "★★★",
        "mdp": ["compréhensive", "compréhensif"],
        "indice": "Pas si loin de Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch",
        "titre": "Comhbhách — Compréhensive",
        "langue": "Irlandais",
        "definition": "Exprime une empathie profonde, la capacité de ressentir avec l'autre et d'accueillir ses émotions sans jugement.",
        "recompense": "🎁 100 bisous",
        "photo" : "irlande.jpg"
    },
    {
        "id": 16,
        "difficulte": "★★",
        "mdp": ["sociable", "social", "sociale"],
        "indice": "Je comprends toujours pas pourquoi ce pays est en haut",
        "titre": "Gezellig — Sociable",
        "langue": "Néerlandais",
        "definition": "Qualifie une personne conviviale, chaleureuse et pétillante qui crée instantanément une atmosphère accueillante.",
        "recompense": "🎁 Attaque de Câlin",
        "photo" : "hamster.jpg"
    },
    {
        "id": 17,
        "difficulte": "★★★★",
        "mdp": ["mature"],
        "indice": "Langue officiel dans les pays suivants : TZ/KE/UG/RW",
        "titre": "Mkomavu — Mature",
        "langue": "Swahili",
        "definition": "Vient du verbe « mûrir au soleil comme un fruit » : désigne une personne accomplie, solide et posée.",
        "recompense": "🎁 Bon pour un plat de ce continent fait maison",
        "photo" : "blonville.jpg"
    },
    {
        "id": 18,
        "difficulte": "★",
        "mdp": ["naturelle", "naturel"],
        "indice": "Tu me rejoindra à Bologna !! ",
        "titre": "Ha sprezzatura — Naturelle",
        "langue": "Italien",
        "definition": "Concept né à la Renaissance : l'art d'être brillante et élégante sans jamais laisser paraître le moindre effort.",
        "recompense": "🎁 Mozzarella miam miam",
        "photo" : "citron.jpg"
    },
    {
        "id": 19,
        "difficulte": "★★★",
        "mdp": ["généreuse", "généreux"],
        "indice": "Origine du créateur du théorème suivant : Dans un triangle rectangle, la longueur de l'hypoténuse au carré vaut la somme des carrés des longueurs des deux autres cotés",
        "titre": "Φιλότιμη — Généreuse",
        "langue": "Grec",
        "definition": "Issu du concept de « filotimo » : une générosité du cœur mêlée au sens de l'honneur et au don de soi désintéressé.",
        "recompense": "🎁 Attaque de bisous",
        "photo" : 'bisous.jpg'
    },
    {
        "id": 20,
        "difficulte": "★★★★",
        "mdp": ["élégante", "élégant"],
        "indice": "On veut y aller avec Jeanne et Léon",
        "titre": "Zarif — Élégante",
        "langue": "Ouzbek (ou Turc)",
        "definition": "Réunit l'élégance physique, la grâce des gestes et une grande délicatesse dans la façon de s'exprimer.",
        "recompense": "🎁 massage pour les cuisses"
    },
    {
        "id": 21,
        "difficulte": "★★★",
        "mdp": ["courageuse", "courageux"],
        "indice": "Pays d'Europe, dont la capital commence par un T",
        "titre": "Trimëreshë — Courageuse",
        "langue": "Albanais",
        "definition": "Féminin de « trim » (héros) : salue une bravoure exemplaire et une grande force de caractère face à l'adversité.",
        "recompense": "🎁 Joyeux Anniversaire !!!!!!!!!!!!!!!!!!!!!",
        "photo" : "anniversaire.jpg"
    },
    {
        "id": 22,
        "difficulte": "★★★★★",
        "mdp": ["jolie", "joli"],
        "indice": "Un ami saurait traduire",
        "titre": "அழகான — Jolie",
        "langue": "Tamoul",
        "definition": "Exprime une beauté harmonieuse et gracieuse qui touche autant l'apparence que l'allure générale.",
        "recompense": "🎁 Massage pour tout le corps",
        "photo" : "velo.jpg"
    },
    {
        "id": 23,
        "difficulte": "★★★★",
        "mdp": ["intelligente"],
        "indice": "Ma moms y a vomi 30 fois pour un ananas.... ",
        "titre": "समझदार — Intelligente",
        "langue": "Hindi",
        "definition": "Bien plus que l'intelligence scolaire : la finesse d'esprit, le discernement et la sagesse humaine.",
        "recompense": "🎁 Bon pour un Butter Chicken fait maison",
        "photo" : "chicken.jpg"
    },
    {
        "id": 24,
        "difficulte": "★★★★★",
        "mdp": ["surprenante", "surprenant"],
        "indice": "La solution est en toi",
        "titre": "Ku doy waar — Surprenante",
        "langue": "Wolof",
        "definition": "Signifie littéralement « quelqu'un qui dépasse l'entendement » — qui étonne constamment par son originalité.",
        "recompense": "🎁 Surprise hihihi",
        "photo" : "fleur.jpg"
    },
]

# 6. En-tête et barre de progression
st.title("🎁 Les 24 Boîtes....")
st.markdown('<p class="sous-titre"> 24 jours / 24 langes / 24 compliment /= 24 mot de passe / 24 surprise</p>', unsafe_allow_html=True)

nb_debloquees = len(st.session_state.debloquees)
st.progress(nb_debloquees / 24, text=f"Boîtes débloquées : {nb_debloquees} / 24")
st.write("")

# 7. Vérification du mot de passe et affichage photo
def verifier_mdp(boite_id: int, bons_mdps: list):
    saisie = normaliser(st.session_state[f"input_{boite_id}"])
    if saisie in [normaliser(m) for m in bons_mdps]:
        st.session_state.debloquees.add(boite_id)
        st.balloons()
    else:
        st.toast(f"Boîte #{boite_id} : ERREUR: il vous faut encore creuser les méninges", icon="🔒")

@st.dialog("📸 Souvenir révélé")
def afficher_photo(titre: str, chemin_image: str, legende: str = ""):
    st.subheader(titre)
    if chemin_image.startswith("http") or os.path.exists(chemin_image):
        st.image(chemin_image, caption=legende)
    else:
        st.error(f"Fichier introuvable : `{chemin_image}` (vérifie le nom du dossier et l'extension).")

# 8. Affichage de la grille (3 colonnes x 8 lignes)
aujourdhui = date.today()
colonnes = st.columns(3)

for index, boite in enumerate(BOITES):
    col = colonnes[index % 3]
    b_id = boite["id"]
    diff = boite["difficulte"]
    style_d = STYLES_DIFFICULTE.get(diff, STYLES_DIFFICULTE["★"])

    # Date de déblocage de l'indice : J+1 (ex: boîte 1 -> 2 déc., boîte 2 -> 3 déc.)
    date_deblocage_indice = date(2026, 12, b_id + 1)
    indice_disponible = aujourdhui >= date_deblocage_indice

    with col:
        with st.container(border=True):
            st.markdown('<span class="boite-rose" style="display:none;"></span>', unsafe_allow_html=True)

            if b_id in st.session_state.debloquees:
                # --- BOÎTE OUVERTE ---
                st.markdown(f"### 🔓 {boite['titre']}")
                st.markdown(f"**Langue :** {boite['langue']}")
                if boite["definition"]:
                    st.markdown(f"**Définition :** {boite['definition']}")
                st.info(f"**Récompense :** {boite['recompense']}")
                if boite.get("photo"):
                    if st.button("🖼️ Voir la photo", key=f"btn_photo_{b_id}"):
                        afficher_photo(boite["titre"], boite["photo"], boite["recompense"])
            else:
                # --- BOÎTE VERROUILLÉE ---
                col_titre, col_diff = st.columns([2, 1])
                with col_titre:
                    st.markdown(f"### 🔒 Boîte #{b_id}")
                with col_diff:
                    st.markdown(
                        f'<div style="text-align:right; padding-top:10px;">'
                        f'<span style="color: {style_d["couleur"]}; '
                        f'background-color: {style_d["fond"]}; '
                        f'border: 1px solid {style_d["bordure"]}; '
                        f'padding: 3px 10px; border-radius: 999px; '
                        f'font-size: 0.9rem; font-weight: bold;">{diff}</span>'
                        f'</div>',
                        unsafe_allow_html=True
                    )

                st.text_input(
                    "Mot de passe :",
                    key=f"input_{b_id}",
                    placeholder="Mot de passe + Entrée...",
                    on_change=verifier_mdp,
                    args=(b_id, boite["mdp"]),
                    label_visibility="collapsed"
                )

                # Gestion de l'indice avec verrouillage J+1
                if not indice_disponible:
                    st.button(
                        f"⏳ Indice dispo le {b_id + 1} déc.",
                        key=f"btn_indice_lock_{b_id}",
                        disabled=True
                    )
                elif b_id in st.session_state.indices_reveles:
                    texte_indice = boite["indice"] if boite["indice"] else "Pas d'indice pour celle-ci !"
                    st.caption(f"💡 {texte_indice}")
                else:
                    if st.button("💡 Indice", key=f"btn_indice_{b_id}"):
                        st.session_state.indices_reveles.add(b_id)
                        st.rerun()