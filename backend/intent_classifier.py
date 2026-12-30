
def classify_career_intent(question):

    question = question.lower()

    # 1. Career suitability
    suitability_keywords = [
        "what jobs",
        "which jobs",
        "suitable for",
        "suitable roles",
        "career options",
        "what roles",
        "which roles",
        "jobs can i apply",
        "roles can i apply"
    ]

    # 2. Career transition
    transition_keywords = [
        "switch to",
        "move into",
        "transition to",
        "transition into",
        "change my career",
        "change career",
        "from ai",
        "from python",
        "from software",
        "can i become"
    ]

    # 3. Skill assessment
    assessment_keywords = [
        "rate my skills",
        "rate my current skills",
        "evaluate my skills",
        "evaluate my current skills",
        "assess my skills",
        "assess my current skills",
        "skill assessment",
        "how strong",
        "rate my resume",
        "evaluate my resume",
        "my skills for"
    ]

    # 4. Target role analysis
    target_keywords = [
        "become a",
        "become an",
        "for a ",
        "for an ",
        "to become",
        "prepare for",
        "requirements for",
        "skills required for",
        "what should i learn to become",
        "analyze my resume for"
    ]

    # 5. Project analysis
    project_keywords = [
        "explain my project",
        "explain my projects",
        "explain both my projects",
        "analyze my project",
        "analyze my projects",
        "analyze both my projects",
        "project details",
        "project implementation",
        "project technologies",
        "projects in my resume",
        "performance of my project",
        "performance results",
        "features of my project",
        "my projects",
        "both my projects"
    ]

    # 6. General career guidance
    general_keywords = [
        "what skills should i learn",
        "which skills should i learn",
        "career guidance",
        "career advice",
        "job market",
        "in demand skills",
        "future skills",
        "get a job",
        "improve my career"
    ]

    if any(word in question for word in suitability_keywords):
        return "career_suitability"

    elif any(word in question for word in transition_keywords):
        return "career_transition"

    elif any(word in question for word in assessment_keywords):
        return "skill_assessment"

    elif any(word in question for word in target_keywords):
        return "target_role_analysis"

    elif (
        any(word in question for word in project_keywords)
        or (
            "project" in question
            and any(
                word in question
                for word in [
    "explain",
    "analyze",
    "describe",
    "tell me about",
    "details",
    "features",
    "technologies",
    "implementation",
    "performance",
    "improvements",
    "improve",
    "accuracy",
    "architecture",
    "working",
    "how does"
]
            )
        )
    ):
        return "project_analysis"

    elif any(word in question for word in general_keywords):
        return "general_career_guidance"

    else:
        return "general_career_guidance"
