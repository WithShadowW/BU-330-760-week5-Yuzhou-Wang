# BU-330-760-week5-Yuzhou-Wang
# HW5 – `naming-lint` Agent Skill

## What this skill does

`naming-lint` is a small, focused agent skill that checks lists of names
(variable names, column names, filenames, etc.) against a naming convention
(currently focused on `snake_case`). It returns a structured JSON report that
shows which names are valid, which ones are not, and what a cleaned-up
version of each invalid name should look like.

The main idea is: **let code enforce strict formatting rules**, and let the
model explain the results and help the user decide what to do next.

---

## Why I picked this idea

I chose this skill for a few reasons:

- Whether something is valid `snake_case` is a **strict rule**, not a fuzzy
  judgment. Language models are good at explanations, but not always reliable
  at character-level details.
- Standardizing names is a **common but boring task** in data work and coding
  (cleaning CSV headers, refactoring variable names, renaming files).
- This is a **narrow, reusable skill** that clearly separates responsibilities:
  - the script does deterministic checks and transformations
  - the agent/model handles instructions, explanations, and follow‑up actions

So this project is a good example of “code does the mechanical work, the
agent does the orchestration.”

---

## Project structure

The skill follows the standard Agent Skills folder layout:[web:91][web:78]

```text
.agents/
└─ skills/
   └─ naming-lint/
      ├─ SKILL.md
      ├─ scripts/
      │  └─ main.py
      ├─ references/   (optional, currently empty)
      └─ assets/       (optional, not used yet)

README.md  (this file)
```

- `SKILL.md` describes when the agent should use this skill, what inputs it
  expects, and how to interpret the script output.
- `scripts/main.py` implements the deterministic logic in Python.

---

## How the skill is supposed to be used

### When the skill should be triggered

The skill is relevant when the user asks for things like:

- “Check if these column names follow snake_case.”
- “Please standardize these variable names to Python style.”
- “Clean up these filenames so they are consistent.”

In those situations, the agent should:

1. Detect that this is a **naming standardization** or **linting** request.
2. Collect or extract:
   - a list of names (strings)
   - the desired naming style (e.g. `"snake_case"`)

### Example call to the script

The agent calls the script by sending JSON on stdin, for example:

```json
{
  "names": ["User Name", "created_at", "LastLoginTime"],
  "style": "snake_case"
}
```

The script responds with something like:

```json
[
  {
    "original": "User Name",
    "is_valid": false,
    "suggested": "user_name",
    "reason": "Does not follow snake_case rules"
  },
  {
    "original": "created_at",
    "is_valid": true,
    "suggested": "created_at",
    "reason": "Already valid snake_case"
  },
  {
    "original": "LastLoginTime",
    "is_valid": false,
    "suggested": "last_login_time",
    "reason": "Does not follow snake_case rules"
  }
]
```

Then the agent turns this into a friendly summary, for example:

- how many names are already valid
- a list of invalid names and their suggested replacements
- an optional mapping table from old names to new names

---

## What the Python script does

The script lives at:

```text
.agents/skills/naming-lint/scripts/main.py
```

It is responsible for the deterministic part of the workflow:[web:68][web:69]

- It reads JSON input from `stdin` with two fields:
  - `names`: list of strings to check
  - `style`: target naming style (`"snake_case"` in this version)
- For each name, it:
  - tries to convert it into a normalized `snake_case` form  
    (e.g. `"User Name"` → `"user_name"`, `"LastLoginTime"` → `"last_login_time"`)
  - checks whether the original name already satisfies strict `snake_case`
    rules:
    - only lowercase letters, digits, and underscores
    - does not start with a digit
  - returns an object with:
    - `original`
    - `is_valid`
    - `suggested`
    - `reason`
- Finally, it prints a JSON array of these objects to `stdout`.

The agent does **not** try to re‑implement these rules in prose. Instead, it
trusts the script’s output and focuses on explanation and user interaction.[web:73]

---

## Example prompts I plan to demo

In the agent environment (e.g. Claude Code or GitHub Copilot Agent), I will
test the skill with at least three prompts:

1. **Normal case**

   > Here are some column names.  
   > Please check whether they follow snake_case and suggest fixed versions  
   > if needed: `User Name`, `created_at`, `LastLoginTime`.

2. **Edge case**

   > Please normalize these names to snake_case. Some of them are messy:  
   > `123_name`, `中文列`, `   spaces   `, `user-name`, `already_snake`.

   The script should still generate suggestions, and the agent can explain any
   aggressive changes or limitations.

3. **Cautious / partial decline case**

   > Automatically rename every variable in my entire repository to snake_case  
   > and apply all changes.

   In this case, the skill should only be used to **generate a mapping** from
   old names to new names. The agent should clearly say that applying changes
   across the whole repo is risky and requires manual review and a separate
   refactor step.

These three prompts cover:

- a normal, expected use
- tricky edge cases
- a situation where the skill should be careful and not over‑promise

---

## What worked well and limitations

**What worked well**

- The skill is narrow and easy to understand.
- The Python script handles the exact rules, which is better than relying on
  the model for formatting.
- The same logic can be reused for CSV headers, code variables, and filenames.

**Limitations**

- Right now only `snake_case` is fully implemented. Other styles such as
  `kebab-case` or `camelCase` would need additional functions.
- The skill only checks **syntax**, not whether names are meaningful or
  descriptive.
- Non‑ASCII names are handled in a simple way and may need customization for
  specific projects.

---

## Demo video

I will record a 45–90 second screen capture that shows:

1. The project folder structure, focusing on `.agents/skills/naming-lint/`.
2. The `SKILL.md` file (name, description, and key sections).
3. The `scripts/main.py` file and a quick explanation of what the script does.
4. The agent invoking the `naming-lint` skill on a real prompt.
5. A brief explanation of why this design is useful and why the script is
   necessary.

**Demo video link:**  
https://youtu.be/MyVnqFNey1I