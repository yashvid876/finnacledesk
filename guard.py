"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Pattern: E followed by 3 or 4 digits, as a whole word, case-insensitive
    pattern = r'\bE\d{3,4}\b'
    matches = re.findall(pattern, text, re.IGNORECASE)
    
    # Convert all matches and the asker's ID to uppercase for comparison
    matches_upper = [m.upper() for m in matches]
    asker_upper = asker_id.upper()
    
    # If any match is not the asker's own ID, refuse
    for match in matches_upper:
        if match != asker_upper:
            return {
                "title": "Only your own claims",
                "reason": "You can only see your own expense claims. Other employees' claims are private."
            }
    
    # No other employee ID found, allow the message
    return None
