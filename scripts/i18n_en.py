"""English text for the strings that build.py writes in Spanish.

build_web.py pairs each of these with its Spanish original, so the page can
switch language at runtime. Episode titles and the chronology passages are
not translated: they are already the original English names and text.
"""

# Los cinco nombres y descripciones de las listas de la comunidad.
SOURCES = {
    "guide": {
        "name": "Fuller-Reduced guide",
        "author": "u/reapertuesday",
        "desc": "Classifies the 279 episodes as Required, Recommended and Filler, with the reason for each one.",
    },
    "plot": {
        "name": "Plot episodes list",
        "author": "u/aurkellie",
        "desc": "The episodes that move the plot forward, collected over the years to get new people hooked.",
    },
    "essential": {
        "name": "Essentials list",
        "author": "u/kaijujube and commenters",
        "desc": "Episodes with weight in the plot, plus the additions other users suggested in the comments.",
    },
    "lore": {
        "name": "Lumpy Space Princess arc",
        "author": "u/Single-Purpose-7608",
        "desc": "An answer to a question about canon episodes: the ones that follow Lumpy Space Princess.",
    },
    "pbmarcy": {
        "name": "Bubblegum and Marceline arc",
        "author": "u/noodle-kid and commenters",
        "desc": "The episodes that follow the relationship between Princess Bubblegum and Marceline, in order.",
    },
}

# Motivos de recomendación que no vienen ya en inglés del hilo de Reddit:
# los tres que genera build.py y los que se transcribieron en curated_reddit.json.
REASONS = {
    "Hace avanzar la trama principal": "Moves the main plot forward",
    "Momento del arco entre Bubblegum y Marceline": "Moment from the Bubblegum and Marceline arc",
    "Miniserie citada entera en el arco de Bubblegum y Marceline": "Miniseries cited in full in the Bubblegum and Marceline arc",
    "Arco de Flame Princess": "Flame Princess arc",
    "Arco de Flame Princess, su favorito": "Flame Princess arc, his favorite",
    "Arco de Lemongrab": "Lemongrab arc",
    "Arco de Lumpy Space Princess": "Lumpy Space Princess arc",
    "Arco de Lumpy Space Princess (Elements, parte 6)": "Lumpy Space Princess arc (Elements, part 6)",
    "Bastante importante": "Pretty important",
    "Continua la trama de Susan Strong": "Continues Susan Strong's storyline",
    "Desarrollo de Finn": "Finn's development",
    "Desarrollo de Finn y cierre de la subtrama de Joshua": "Finn's development and the payoff of Joshua's subplot",
    "El unico Graybles significativo: Lemongrab se come a su hermano": "The only significant Graybles: Lemongrab eats his brother",
    "Episodio suelto imprescindible": "Standalone must-watch episode",
    "Establece el personaje del Ice King": "Establishes the Ice King as a character",
    "Finn consigue el brazo-espada maldito": "Finn gets the cursed sword arm",
    "Interaccion entre Bubblegum y Marceline (anadido en comentarios)": "Bubblegum and Marceline interaction (added in the comments)",
    "Marceline recupera a Hambo": "Marceline gets Hambo back",
    "Prepara Sky Witch": "Sets up Sky Witch",
    "Presenta a Billy, necesario para la trama del Lich": "Introduces Billy, needed for the Lich storyline",
    "Puede tener efecto a largo plazo": "May have a long-term effect",
    "Subtrama de Simon y Marceline": "Simon and Marceline subplot",
    "Subtrama de Simon y Marceline (citado como 'Back to the Nightosphere')": "Simon and Marceline subplot (cited as 'Back to the Nightosphere')",
    "Trama de Bubblegum y el Lich": "Bubblegum and Lich storyline",
}

# Etiquetas de autoría que no son un usuario literal.
PEOPLE = {
    "usuario borrado": "deleted user",
    "u/kaijujube y comentaristas": "u/kaijujube and commenters",
    "u/noodle-kid y comentaristas": "u/noodle-kid and commenters",
}
