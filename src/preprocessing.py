import re

# Funksioni për pastrimin e tekstit
def clean_text(text):
    # Shndërrimi i tekstit në shkronja të vogla
    text = text.lower()

    # Largimi i karaktereve speciale dhe numrave
    text = re.sub(r"[^a-z\s]", "", text)

    # Largimi i hapësirave të tepërta
    text = " ".join(text.split())

    return text