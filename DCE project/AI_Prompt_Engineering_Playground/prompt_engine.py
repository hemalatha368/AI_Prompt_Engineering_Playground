def generate_prompt(task, technique):
    prompts = {

        "zero_shot": f"""
Perform the following task directly and clearly:

Task: {task}

Provide an accurate, well-structured and useful response.
""",

        "few_shot": f"""
Perform the following task using the examples as guidance.

Task: {task}

Example:
Input: Explain photosynthesis
Output: Explain photosynthesis in simple language with key steps and an example.

Now perform the task:
{task}
""",

        "self_consistency": f"""
Solve the following task using multiple possible reasoning approaches.

Task: {task}

Consider different possible approaches and compare them.
Then provide the most accurate and consistent final answer.
""",

        "tree_of_thought": f"""
Analyze the following task by exploring multiple possible approaches.

Task: {task}

1. Identify the problem.
2. Explore different possible approaches.
3. Compare the approaches.
4. Select the best approach.
5. Provide the final answer clearly.
""",

        "react": f"""
Solve the following task using the ReAct approach.

Task: {task}

Follow this process:
1. Think about the task.
2. Identify the information or reasoning needed.
3. Take the appropriate action.
4. Evaluate the result.
5. Provide the final answer.
"""
    }

    return prompts.get(
        technique,
        f"Complete the following task clearly: {task}"
    )