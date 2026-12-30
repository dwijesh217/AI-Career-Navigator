
import re


# ==========================================
# 1. SKILL DEFINITIONS
# ==========================================

SKILL_ALIASES = {
    "python": ["python"],
    "sql": ["sql", "structured query language"],
    "java": ["java"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "dl"],
    "tensorflow": ["tensorflow", "tensor flow"],
    "pytorch": ["pytorch", "py torch"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "random forest": ["random forest"],
    "xgboost": ["xgboost", "xg boost"],
    "fastapi": ["fastapi", "fast api"],
    "django": ["django"],
    "flask": ["flask"],
    "rest api": ["rest api", "rest apis", "restful api", "restful apis"],
    "llm": ["llm", "llms", "large language model", "large language models"],
    "rag": ["rag", "retrieval augmented generation"],
    "langchain": ["langchain"],
    "llamaindex": ["llamaindex", "llama index"],
    "prompt engineering": ["prompt engineering"],
    "streamlit": ["streamlit"],
    "mysql": ["mysql"],
    "git": ["git"],
    "docker": ["docker"],
    "aws": ["aws", "amazon web services"],
    "power bi": ["power bi", "powerbi"],
    "excel": ["excel", "microsoft excel"]
}

SKILL_KEYWORDS = list(SKILL_ALIASES.keys())


# ==========================================
# 2. TEXT PROCESSING
# ==========================================

def split_into_sentences(text):
    """Split text into smaller sections for evidence extraction."""

    return re.split(r"(?<=[.!?])\s+|\n+", text)


def find_skill_matches(text):
    """
    Find recognized skills and their actual text variations.

    Returns a dictionary containing canonical skill names
    and the matched text.
    """

    text = text.lower()

    found_skills = {}

    for skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):

                found_skills[skill] = alias
                break

    return found_skills


# ==========================================
# 3. SKILL EXTRACTION
# ==========================================

def extract_skills(text):
    """Extract normalized skill names from text."""

    if not text:
        return []

    return list(find_skill_matches(text).keys())


# ==========================================
# 4. EVIDENCE EXTRACTION
# ==========================================

def extract_skill_evidence(resume_text, skills):
    """
    Extract resume sentences containing each recognized skill.

    This identifies textual evidence, not practical proficiency.
    """

    sentences = split_into_sentences(resume_text)

    evidence = {}

    for skill in skills:

        aliases = SKILL_ALIASES.get(skill, [skill])

        matching_sentences = []

        for sentence in sentences:

            sentence_lower = sentence.lower()

            for alias in aliases:

                pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

                if re.search(pattern, sentence_lower):

                    cleaned_sentence = sentence.strip()

                    if cleaned_sentence:
                        matching_sentences.append(cleaned_sentence)

                    break

        evidence[skill] = matching_sentences[:3]

    return evidence


# ==========================================
# 5. REQUIRED / PREFERRED CLASSIFICATION
# ==========================================

PREFERRED_INDICATORS = [
    "preferred",
    "preferably",
    "nice to have",
    "good to have",
    "bonus",
    "desirable",
    "optional",
    "added advantage",
    "additional advantage",
    "plus point"
]


def classify_requirement(skill, job_description):
    """
    Identify whether a skill appears in a preferred context.

    This is a basic text-based classification.
    It is not a complete understanding of job requirements.
    """

    sentences = split_into_sentences(job_description)

    aliases = SKILL_ALIASES.get(skill, [skill])

    for sentence in sentences:

        sentence_lower = sentence.lower()

        skill_found = False

        for alias in aliases:

            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, sentence_lower):
                skill_found = True
                break

        if skill_found:

            if any(
                indicator in sentence_lower
                for indicator in PREFERRED_INDICATORS
            ):
                return "preferred"

    return "required"


# ==========================================
# 6. ALTERNATIVE REQUIREMENT DETECTION
# ==========================================

def extract_alternative_groups(job_description, skills):
    """
    Detect simple alternatives such as:

    FastAPI or Flask
    Django or Flask

    Only directly connected alternatives are grouped.
    """

    alternative_groups = []

    sentences = split_into_sentences(job_description)

    for sentence in sentences:

        sentence_lower = sentence.lower()

        occurrences = []

        for skill in skills:

            aliases = SKILL_ALIASES.get(skill, [skill])

            for alias in aliases:

                pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

                for match in re.finditer(pattern, sentence_lower):

                    occurrences.append({
                        "skill": skill,
                        "start": match.start(),
                        "end": match.end()
                    })

                break

        occurrences.sort(key=lambda item: item["start"])

        for index in range(len(occurrences) - 1):

            first = occurrences[index]
            second = occurrences[index + 1]

            separator = sentence_lower[
                first["end"]:second["start"]
            ]

            if re.search(r"\bor\b", separator):

                group = [first["skill"], second["skill"]]

                if group not in alternative_groups:
                    alternative_groups.append(group)

    return alternative_groups


# ==========================================
# 7. MAIN RESUME MATCHING ENGINE
# ==========================================

def match_resume(resume_text, job_description):

    if not resume_text or not job_description:

        return {
            "message": "Resume text and job description are required."
        }

    # Extract skills from resume and job description.

    resume_skills = extract_skills(resume_text)

    required_job_skills = extract_skills(job_description)

    if not required_job_skills:

        return {
            "message": "No recognized skills found in the job description."
        }

    # Extract evidence from resume.

    evidence = extract_skill_evidence(
        resume_text,
        resume_skills
    )

    # Identify alternatives.

    alternative_groups = extract_alternative_groups(
        job_description,
        required_job_skills
    )

    # Identify skills that belong to alternative groups.

    alternative_skills = set()

    for group in alternative_groups:
        alternative_skills.update(group)

    # Classify job requirements.

    preferred_skills = []
    required_skills = []

    for skill in required_job_skills:

        requirement_type = classify_requirement(
            skill,
            job_description
        )

        if requirement_type == "preferred":
            preferred_skills.append(skill)

        else:
            required_skills.append(skill)

    # Match required skills.

    matched_skills = []
    missing_skills = []

    processed_skills = set()

    required_units = []

    # Process alternative groups first.

    for group in alternative_groups:

        group_required = [
            skill for skill in group
            if skill in required_skills
        ]

        if not group_required:
            continue

        processed_skills.update(group_required)

        matched_options = [
            skill for skill in group_required
            if skill in resume_skills
        ]

        if matched_options:

            for skill in matched_options:

                if skill not in matched_skills:
                    matched_skills.append(skill)

            required_units.append(True)

        else:

            missing_skills.append(
                " or ".join(group_required)
            )

            required_units.append(False)

    # Process remaining required skills.

    for skill in required_skills:

        if skill in processed_skills:
            continue

        if skill in resume_skills:

            matched_skills.append(skill)
            required_units.append(True)

        else:

            missing_skills.append(skill)
            required_units.append(False)

    # Process preferred skills separately.

    matched_preferred_skills = [
        skill for skill in preferred_skills
        if skill in resume_skills
    ]

    missing_preferred_skills = [
        skill for skill in preferred_skills
        if skill not in resume_skills
    ]

    # Calculate required-skill compatibility.

    total_required_units = len(required_units)

    if total_required_units:

        score = (
            sum(required_units) / total_required_units
        ) * 100

    else:
        score = 100.0

    # Return structured matching results.

    return {

        "compatibility_score": round(score, 2),

        "score_type": "Required skill coverage",

        "resume_skills": resume_skills,

        "required_skills": required_skills,

        "preferred_skills": preferred_skills,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "matched_preferred_skills": matched_preferred_skills,

        "missing_preferred_skills": missing_preferred_skills,

        "alternative_groups": alternative_groups,

        "evidence": evidence,

        "total_required_skills": total_required_units,

        "total_preferred_skills": len(preferred_skills)

    }
