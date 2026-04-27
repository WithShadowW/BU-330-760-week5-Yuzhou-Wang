import sys
import json
import re

def to_snake_case(name: str) -> str:
    """
    Convert an arbitrary name into a simple snake_case form.
    Examples:
    - "User Name" -> "user_name"
    - "LastLoginTime" -> "last_login_time"
    """
    # Replace non-alphanumeric characters with spaces
    cleaned = re.sub(r'[^0-9a-zA-Z]+', ' ', name)
    # Split camelCase / PascalCase boundaries: "UserName" -> "User Name"
    cleaned = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', cleaned)
    parts = cleaned.strip().split()
    if not parts:
        return ""
    return "_".join(p.lower() for p in parts)

def is_valid_snake(name: str) -> bool:
    """
    Check if a name is valid snake_case:
    - only lowercase letters, digits, and underscores
    - does not start with a digit
    """
    return bool(re.match(r'^[a-z_][a-z0-9_]*$', name))

def process_names(names, style: str):
    """
    Validate and normalize a list of names according to the given style.
    For now, this implementation focuses on snake_case.
    """
    results = []
    style = style.strip()

    for n in names:
        if not isinstance(n, str):
            original = str(n)
        else:
            original = n

        if style == "snake_case":
            suggested = to_snake_case(original)
            valid = is_valid_snake(original)
            if valid:
                reason = "Already valid snake_case"
            else:
                reason = "Does not follow snake_case rules"
        else:
            # Simplified: only snake_case is implemented for now
            suggested = original
            valid = True
            reason = "Requested style not supported yet; treated as valid"

        results.append({
            "original": original,
            "is_valid": valid,
            "suggested": suggested,
            "reason": reason
        })

    return results

def main():
    """
    Read JSON input from stdin, process names, and print JSON output.

    Expected input format:
    {
      "names": ["User Name", "created_at", "LastLoginTime"],
      "style": "snake_case"
    }

    Output: a JSON array of objects:
    [
      {
        "original": "User Name",
        "is_valid": false,
        "suggested": "user_name",
        "reason": "Does not follow snake_case rules"
      },
      ...
    ]
    """
    data = sys.stdin.read().strip()
    if not data:
        print(json.dumps({"error": "No input provided"}, ensure_ascii=False))
        return

    try:
        payload = json.loads(data)
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON input"}, ensure_ascii=False))
        return

    names = payload.get("names", [])
    style = payload.get("style", "snake_case")

    if not isinstance(names, list):
        print(json.dumps({"error": "names must be a list"}, ensure_ascii=False))
        return

    results = process_names(names, style)
    print(json.dumps(results, ensure_ascii=False))

if __name__ == "__main__":
    main()