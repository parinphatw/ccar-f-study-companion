# 6 Put instructions and settings in the right place

## The decision

Choose a scope based on who needs an instruction or setting. **Natural-language guidance describes expectations. Security controls enforce limits.**

## Separate instructions from settings

[CLAUDE.md provides persistent project or personal context](https://code.claude.com/docs/en/memory). Rules can also live in `.claude/rules`, including rules scoped to particular paths. Relevant instruction files become part of the model's context.

Keep that guidance concise and inspect which files load. Conflicting prose is not a dependable way to enforce a requirement. Auto memory is separate from instructions maintained by the team.

[Claude Code settings](https://code.claude.com/docs/en/settings) are JSON configuration. They can come from user, shared-project, project-local, and managed sources. Common paths include:

- `~/.claude/settings.json` for user settings
- `.claude/settings.json` for shared project settings
- `.claude/settings.local.json` for local project settings

Settings have their own precedence and merging rules. Do not assume a universal “last file wins” rule applies to both settings and natural-language instructions. Use managed policy for organization-enforced configuration.

<span id="worked-example"></span>

## Example: Put four team requirements in the right places

<section class="worked-example" aria-labelledby="example-6-title">

<p class="example-label">Worked example</p>

<h3 id="example-6-title">Match each requirement to its scope and enforcement</h3>

**Situation:** Northstar's development team has four requirements. Each belongs in a different place.

1. **Everyone must run the same tests before opening a pull request.** Document the shared test command and expectations in repository guidance.
2. **One developer prefers a different terminal appearance.** Put that preference in user settings.
3. **A developer needs a temporary override for this project.** Keep the override local to that developer's project configuration.
4. **The assistant must not access production credentials.** Enforce that restriction through permissions and infrastructure controls. A sentence in `CLAUDE.md` is not enough.

**Monorepo detail:** Frontend formatting rules should not govern database migrations. Put specialized guidance near the relevant code or use path-scoped rules. Keep root instructions focused on repository-wide facts and links to specialized material.

**Outcome:** Shared guidance reaches the team, personal preferences stay personal, and sensitive restrictions have enforceable controls.

<p class="example-takeaway"><strong>Takeaway:</strong> Choose scope for the intended audience, then choose enforcement strong enough for the requirement.</p>

</section>

<span id="paths-and-syntax-worth-recognizing"></span>

## Recognize instruction paths and commands

Common locations and syntax include:

- **User guidance:** `~/.claude/CLAUDE.md`
- **Shared repository guidance:** `CLAUDE.md` or `.claude/CLAUDE.md`
- **Directory-specific guidance:** A `CLAUDE.md` file for conventions in that part of the repository
- **Imports:** An `@` reference to another instruction file
- **Inspection:** `/memory` to inspect relevant instruction sources

Imports help keep standards modular. Inspect the loaded sources rather than guessing why a teammate sees different behavior. [Exam guide, objective 3.1](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=12)

## Scope rules to the files that need them

A rule in `.claude/rules` can use YAML frontmatter with a `paths` field containing glob patterns. For example, `**/*.spec.ts` can target tests throughout a repository.

Use a directory's `CLAUDE.md` when the conventions apply only to that subtree. Keep scoped rules focused so unrelated tasks do not load unnecessary guidance.

The exam guide describes path activation in terms of editing. Check the current documentation for the precise loading behavior in your version. [Exam guide, objective 3.3](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf#page=13)

<span id="debug-instruction-problems"></span>

## Debug an ignored instruction

Before adding more text, check:

1. Did the relevant instruction load?
2. Does another instruction contradict it?
3. Does it describe an action clearly enough to follow?
4. Does the requirement need stronger enforcement than prose?

“Write good code” is hard to test. “Run the unit suite for the changed package and report any failures” gives the agent a concrete action and a reportable result.

Do not put secrets in instruction files. The files may be committed, loaded into model context, copied into logs, or shared with collaborators. Refer to approved secret-handling mechanisms instead of including credentials.

## Chapter summary

- Put shared knowledge at shared scope and personal preferences at personal scope.
- Instruction text and settings follow different rules.
- Enforce security-sensitive limits through permissions and the underlying environment.

## Recall questions

1. Where should a team-wide test command be documented?
2. Why is CLAUDE.md insufficient to prohibit a sensitive operation?
3. What should you inspect before adding more instructions to fix an ignored rule?
