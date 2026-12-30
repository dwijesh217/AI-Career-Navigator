
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


RESUME_SECTIONS = [
    "PROFILE",
    "SUMMARY",
    "OBJECTIVE",
    "SKILLS",
    "PROJECTS",
    "EXPERIENCE",
    "EDUCATION",
    "CERTIFICATIONS",
    "ACHIEVEMENTS",
    "LANGUAGES"
]


QUERY_EXPANSIONS = {
    "study": "education degree qualification academic graduation",
    "degree": "education qualification academic graduation study",
    "qualification": "education degree academic graduation",
    "studied": "education degree qualification academic",
    "project": "projects implementation technologies features",
    "technology": "skills tools frameworks libraries",
    "technologies": "skills tools frameworks libraries",
    "tools": "skills technologies frameworks libraries",
    "programming": "coding development languages python java",
    "work": "experience employment projects responsibilities",
    "job": "experience employment career role",
    "certificates": "certifications courses credentials",
}


def chunk_resume(resume_text, chunk_size=900, overlap=150):

    lines = resume_text.splitlines()

    sections = []
    current_section = "GENERAL"
    current_content = []

    for line in lines:

        cleaned_line = line.strip()

        if not cleaned_line:
            continue

        heading = cleaned_line.upper().strip(" :")

        if heading in RESUME_SECTIONS:

            if current_content:
                sections.append(
                    (current_section, "\n".join(current_content))
                )

            current_section = heading
            current_content = []

        else:
            current_content.append(cleaned_line)

    if current_content:
        sections.append(
            (current_section, "\n".join(current_content))
        )

    chunks = []

    for section_name, content in sections:

        if len(content) <= chunk_size:

            chunks.append(
                f"SECTION: {section_name}\n{content}"
            )

        else:

            start = 0

            while start < len(content):

                end = start + chunk_size

                chunk = content[start:end]

                if chunk.strip():

                    chunks.append(
                        f"SECTION: {section_name}\n{chunk}"
                    )

                start += chunk_size - overlap

    return chunks


def expand_query(question):

    words = question.lower().split()

    expanded_terms = []

    for word in words:

        cleaned_word = word.strip(".,?!")

        if cleaned_word in QUERY_EXPANSIONS:

            expanded_terms.append(
                QUERY_EXPANSIONS[cleaned_word]
            )

    return question + " " + " ".join(expanded_terms)


def retrieve_relevant_chunks(
    resume_text,
    question,
    top_k=5
):

    chunks = chunk_resume(resume_text)

    if not chunks:
        return []

    expanded_question = expand_query(question)

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:

        chunk_vectors = vectorizer.fit_transform(chunks)

        question_vector = vectorizer.transform(
            [expanded_question]
        )

        similarities = cosine_similarity(
            question_vector,
            chunk_vectors
        )[0]

        ranked_indices = similarities.argsort()[::-1]

        relevant_chunks = []

        for index in ranked_indices:

            if similarities[index] > 0:

                relevant_chunks.append(chunks[index])

            if len(relevant_chunks) >= top_k:
                break

        return relevant_chunks

    except ValueError:

        return []
