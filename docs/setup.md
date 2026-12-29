# How to set up the global skills

This links the global skills and the [global instructions](global-instructions.md) into your home folder, so the repo holds the only copy.

| Skill | Use |
| --- | --- |
| [lean-comments](../skills/lean-comments/SKILL.md) | Keeps code comments rare and short. |
| [subtract-before-you-add](../skills/subtract-before-you-add/SKILL.md) | Removes dead and duplicated things before adding. |
| [trace-feature](../skills/trace-feature/SKILL.md) | Traces a feature across layers and tests it against a throwaway backend. |
| [modern-web-guidance](../skills/modern-web-guidance/SKILL.md) | Looks up Chrome's Modern Web Guidance before writing or reviewing web UI. |
| [react-next-best-practices](../skills/react-next-best-practices/SKILL.md) | Checklist for React 19 and Next.js 16 (App Router) code. |

The other folders in `skills/` hold placeholders. Do not link them as they are.

The links are live. Whatever this checkout holds, including another branch or an unreviewed change, is what your next session reads. Review changes to these files before you pull or switch. If you move the repo, remove the old links and link again.

## Claude Code

Run from the repo root. The commands skip anything that already exists, so move your own copy aside first.

```sh
mkdir -p ~/.claude/skills
for n in lean-comments subtract-before-you-add trace-feature modern-web-guidance react-next-best-practices; do
  t="$HOME/.claude/skills/$n"
  if [ -e "$t" ] || [ -L "$t" ]; then echo "skipped $t"; else ln -s "$PWD/skills/$n" "$t"; fi
done
t="$HOME/.claude/CLAUDE.md"
if [ -e "$t" ] || [ -L "$t" ]; then echo "skipped $t"; else ln -s "$PWD/docs/global-instructions.md" "$t"; fi
```

Start a new session to load them.

## Codex

Codex reads personal skills from `~/.agents/skills` and follows symlinked folders ([Codex skills docs](https://learn.chatgpt.com/docs/build-skills)). It reads global instructions from `~/.codex/AGENTS.md` ([AGENTS.md docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md)). These steps have not been tried on a Codex install.

```sh
mkdir -p ~/.agents/skills ~/.codex
for n in lean-comments subtract-before-you-add trace-feature modern-web-guidance react-next-best-practices; do
  t="$HOME/.agents/skills/$n"
  if [ -e "$t" ] || [ -L "$t" ]; then echo "skipped $t"; else ln -s "$PWD/skills/$n" "$t"; fi
done
t="$HOME/.codex/AGENTS.md"
if [ -e "$t" ] || [ -L "$t" ]; then echo "skipped $t"; else ln -s "$PWD/docs/global-instructions.md" "$t"; fi
```

## Other agents

Each skill is a folder with a `SKILL.md`. Check the agent's docs for its skills folder and instructions file, then link the same way.

## Plugins

Install this in Claude Code. The global skills do not call it. The global instructions mention `/no-comments`, which comes from pstack.

| Plugin | Needed for | Install |
| --- | --- | --- |
| [t3-pstack](https://github.com/chhoumann/t3-pstack) | pstack workflows in T3 Code | `claude plugin marketplace add chhoumann/t3-pstack`, then `claude plugin install t3-pstack@t3-pstack` |

After installing t3-pstack, run `/setup-pstack` to choose its models. The choice is per machine and is not kept here.

## Not kept here

Skills synced from a Claude account, plugin code, settings, memory and the model choice stay out of this repo.
