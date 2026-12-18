
import spacy
from spacy.matcher import PhraseMatcher

# Load medium English model with word vectors
nlp = spacy.load("en_core_web_md")

SKILL_ALIASES = {
    "python": ["python"],
    "java": ["java"],
    "c++": ["c++"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "natural language processing": ["natural language processing", "nlp"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "sql": ["sql"],
    "mysql": ["mysql"],
    "postgresql": ["postgresql", "postgres"],
    "mongodb": ["mongodb"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs"],
    "node.js": ["node.js", "nodejs"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "data analysis": ["data analysis"],
    "data science": ["data science"],
    "computer vision": ["computer vision"],
    "power bi": ["power bi"],
    "tableau": ["tableau"],
    "excel": ["excel", "ms excel"],
    "git": ["git"],
    "docker": ["docker"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure", "microsoft azure"]
}

# Create skill matcher
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

for skill, aliases in SKILL_ALIASES.items():
    patterns = [nlp.make_doc(alias) for alias in aliases]
    matcher.add(skill, patterns)


def process_resume(text):

    doc = nlp(text)

    # Tokenization
    tokens = [
        token.text for token in doc
        if not token.is_space
    ]

    # Stopword removal
    filtered_words = [
        token.text.lower()
        for token in doc
        if not token.is_stop
        and not token.is_punct
        and not token.is_space
    ]

    # Lemmatization
    lemmas = [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop
        and not token.is_punct
        and not token.is_space
    ]

    # Named Entity Recognition
    entities = [
        {
            "text": ent.text,
            "label": ent.label_
        }
        for ent in doc.ents
    ]

    # Skill extraction from entire resume
    matches = matcher(doc)

    found_skills = set()

    for match_id, start, end in matches:
        skill = nlp.vocab.strings[match_id]
        found_skills.add(skill)

    return {
        "tokens": tokens,
        "filtered_words": filtered_words,
        "lemmas": lemmas,
        "entities": entities,
        "skills": sorted(found_skills)
    }
