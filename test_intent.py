
from backend.intent_classifier import classify_career_intent

questions = [
    # 1. Career Suitability
    "Based on my resume, what jobs am I suitable for?",

    # 2. Target Role Analysis
    "Analyze my resume and tell me what I need to become an SAP Developer.",

    # 3. Skill Assessment
    "Rate my current skills for a Software Developer role.",

    # 4. Career Transition - move into
    "I am an AI/ML fresher. Can I move into a Business Analyst role?",

    # 5. General Career Guidance
    "What skills should I learn to get a job in 2027?",

    # 6. Career Transition - transition into
    "I am an AI/ML fresher. Can I transition into a Business Analyst role?"
]

expected_intents = [
    "career_suitability",
    "target_role_analysis",
    "skill_assessment",
    "career_transition",
    "general_career_guidance",
    "career_transition"
]

print("\n========== INTENT CLASSIFICATION TEST ==========\n")

passed = 0

for index, question in enumerate(questions):

    detected_intent = classify_career_intent(question)
    expected_intent = expected_intents[index]

    print("Question:", question)
    print("Expected:", expected_intent)
    print("Detected:", detected_intent)

    if detected_intent == expected_intent:
        print("Result: PASSED")
        passed += 1
    else:
        print("Result: FAILED")

    print("-" * 60)

print(f"\nFinal Result: {passed}/{len(questions)} tests passed")

if passed == len(questions):
    print("All intent classification tests passed!")
else:
    print("Some tests failed. Check your intent_classifier.py.")
