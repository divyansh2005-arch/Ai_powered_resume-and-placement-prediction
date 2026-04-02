from transformers import pipeline

# Load BERT NER model
ner_model = pipeline("ner", model="dslim/bert-base-NER")


def extract_skills(text):

    entities = ner_model(text)

    skills = []

    for entity in entities:
        word = entity["word"]

        skills.append(word)

    return list(set(skills))