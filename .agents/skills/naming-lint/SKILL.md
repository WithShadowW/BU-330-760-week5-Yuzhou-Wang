---
name: naming-lint
description: Checks lists of names (like variable names, column names, or filenames) against a chosen naming convention (e.g. snake_case, kebab-case, camelCase), and returns a structured report with suggested fixes for invalid names. Use when the user asks to audit or standardize naming.
---

# naming-lint

## When to use this skill
- When the user wants to check or standardize variable names, column names, or filenames.
- When a project or dataset should follow a specific naming convention (e.g. snake_case, kebab-case, camelCase) and the user wants to find violations.
- When preparing data for analytics, refactoring code, or cleaning up a messy CSV header row.

## When not to use this skill
- Do not use for general code review or style guidance beyond naming.
- Do not use for natural language rewriting of names (for example, making names more meaningful).
- Do not try to automatically modify entire files or repositories. Limit the scope to analyzing name lists and suggesting new names.

## Expected inputs
This skill expects:
- A list of names (strings), such as:
  - column names in a CSV
  - variable names in a code snippet
  - filenames
- A desired naming style, for example:
  - "snake_case"
  - "kebab-case"
  - "camelCase"

If the user gives a natural language description like "use Python-style naming", interpret that as snake_case.

## Step-by-step instructions for the agent
1. Detect if the user is asking to check, clean, or standardize names (columns, variables, filenames) against a naming convention.
2. Ask the user for:
   - the list of names (or extract them from provided text/CSV)
   - the desired naming style, if not obvious.
3. Call the `naming-lint` script with:
   - the list of names
   - the normalized style identifier (for example, snake_case, kebab-case, camelCase).
4. Wait for the script to return a structured JSON result for each name, including:
   - original name
   - whether it is valid
   - suggested normalized name
   - a brief reason.
5. Summarize the results for the user:
   - highlight how many names are already valid
   - list invalid names and their suggested replacements
   - optionally group by "safe to auto-fix" vs "needs manual review".
6. When appropriate, offer to:
   - rewrite a header row or variable list using the suggested names
   - generate a small mapping table from old to new names.

## Expected output format
- From the script: a JSON array of objects, each with:
  - `original` (string)
  - `is_valid` (boolean)
  - `suggested` (string)
  - `reason` (string)
- From the agent to the user: a short, human-readable report plus (optionally) a mapping table. For example:

| original    | valid | suggested   | note                           |
|-------------|-------|------------|--------------------------------|
| User Name   | no    | user_name  | Contains space and uppercase   |
| created_at  | yes   | created_at | Already valid snake_case       |

## Limitations and checks
- This skill enforces mechanical naming rules only (characters, separators, casing).
- It does not guarantee that names are semantically meaningful.
- Very long or non-ASCII names may be simplified or normalized; explain any aggressive changes to the user.
- If the desired style is unclear, ask the user to choose (snake_case, kebab-case, camelCase) instead of guessing.