# Product Requirements Document (PRD) - Egg Development Standard

This document defines the strict requirements and standards that must be followed when creating any new Pterodactyl egg for the `ultimate-pterodactyl-eggs` repository.

## 1. Core Requirements
Every new egg must contain at minimum:
- `egg.json`: Validated against the Pterodactyl egg schema.
- `README.md`: Properly formatted documentation.

## 2. Branding & Attribution (MANDATORY)
You must apply the following branding in every new egg's `README.md`:

### Original Project Attribution
```markdown
## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)
```

### Egg Contributor Section
```markdown
## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)  
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)  
Discord: `yadauvanshi1816_`
```

## 3. Configuration Standards
- **Author Field:** Every `egg.json` MUST have `"author": "YADUVANSHI1816_"`.
- **Naming:** Follow `category-software-version` convention.
- **Docker Images:** Only use stable images. Ensure official images use the `library/` prefix if required by the validation script.
- **Persistence:** Define `mounts` for all data-persistent applications (databases, web servers, game servers).
- **Startup:** Startup commands should use `{{VARIABLE}}` substitution for flexibility.

## 4. Documentation Requirements (`README.md`)
Each `README.md` must include:
- A brief description of the software.
- Mandatory branding (see Section 2).
- Features list.
- Clear Installation & Usage instructions.

## 5. Quality Assurance
Before finalizing an egg:
1. **Validation:** Run `python scripts/validate.py` to check JSON schema, directory structure, and branding.
2. **Linting:** Ensure no Unicode/emoji characters are used in scripts (as they cause `UnicodeEncodeError` on Windows systems). Use ASCII alternatives like `[OK]`, `[FAIL]`, etc.
3. **Commit:** Ensure the changes are committed according to project standards.

## 6. Development Workflow
- Work within the designated category directory.
- Verify existing dependencies (don't reinvent `entrypoint.sh` if a common script exists).
- If adding a new category, update the `agent.md` roadmap.
