from difflib import SequenceMatcher

def summarize_text(text):

    sentences = text.split(".")

    summary = " ".join(sentences[:3])

    return summary

def calculate_similarity(original, summary):

    similarity = SequenceMatcher(
        
        None,
        original,
        summary
    ).ratio()

    return round(similarity * 100, 2)