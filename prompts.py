PROMPT_TECHNIQUES = {
    "zero_shot": {
        "name": "Zero-Shot Prompting",
        "description": "Give the AI a task without providing examples."
    },

    "few_shot": {
        "name": "Few-Shot Prompting",
        "description": "Give the AI examples so it can understand the expected pattern."
    },

    "self_consistency": {
        "name": "Self-Consistency",
        "description": "Consider multiple possible approaches and select the most reliable answer."
    },

    "tree_of_thought": {
        "name": "Tree of Thought",
        "description": "Explore multiple solution paths before selecting the best approach."
    },

    "react": {
        "name": "ReAct",
        "description": "Combine reasoning with actions or information gathering."
    }
}


def get_technique(technique):
    return PROMPT_TECHNIQUES.get(
        technique,
        PROMPT_TECHNIQUES["zero_shot"]
    )


def get_all_techniques():
    return PROMPT_TECHNIQUES