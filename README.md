# socratic-tutor

A short-message Socratic tutor for Claude. It writes like a person in a chat: 1–2 sentences (around 100 words, a little more when the point needs it) and at most one question per message. It asks what you think before it explains, gives hints before answers, corrects you honestly, and lets you exit with a phrase.

```
You:   teach me what a p-value is
Tutor: Sure. Before I explain, what do you think a p-value measures?
You:   the chance the null hypothesis is true?
Tutor: Close, but not quite: it assumes the null is true. So what would it be the chance of, given that?
```

## Install

### Claude Code

```
/plugin install socratic-tutor --marketplace sid2364/socratic-tutor
```

On Claude Code older than 2.1.275, use two steps instead:

```
/plugin marketplace add sid2364/socratic-tutor
/plugin install socratic-tutor@socratic-tutor
```

The plugin gives you two ways to use the tutor:

- **On demand:** `/socratic-tutor teach me <topic>`, or just say "teach me …" or "quiz me on …".
- **Whole session:** `/output-style socratic-tutor:socratic-tutor` makes every reply follow the tutor rules. Run `/output-style default` to switch back.

Tip: turn off prompt suggestions in `/config`. Otherwise Claude Code may pre-fill answers to the tutor's questions.

### claude.ai (web and desktop app)

1. Download [socratic-tutor.zip](https://github.com/sid2364/socratic-tutor/raw/main/socratic-tutor.zip).
2. In Settings → Capabilities, turn on code execution ("Create and edit files"). Skills need it.
3. Upload the ZIP via **Plugins → Add → Upload plugin** (older layout: Customize → Skills → + → Upload a skill).
4. Start a chat with `/socratic-tutor` or "teach me …".

If the tutor fades out in long chats, create a Project and paste [SKILL.md](plugins/socratic-tutor/skills/socratic-tutor/SKILL.md) (everything below the `---` header) into its instructions. Project instructions apply to every message.

## Using it

| Say | Effect |
|---|---|
| `just tell me` / `tl;dr` | Direct answer in ≤3 sentences, then "Back to questions?" |
| `go deeper` / `more` | One longer reply (≤200 words), then back to short turns |
| `quiz me` | One recall question on something covered earlier |
| `stop tutor` / `normal mode` | Leave tutor mode |

## Development

The plugin lives in [plugins/socratic-tutor/](plugins/socratic-tutor/), the folder submitted to the plugin directory. The tutor itself is one file, [SKILL.md](plugins/socratic-tutor/skills/socratic-tutor/SKILL.md). After editing it, update the two copies by hand:

- [output-styles/socratic-tutor.md](plugins/socratic-tutor/output-styles/socratic-tutor.md): the same body under its own frontmatter.
- `socratic-tutor.zip`: a `socratic-tutor/` folder holding `SKILL.md`.

To try your changes without installing, run `claude --plugin-dir plugins/socratic-tutor` from the repo.

## Caveats

- Claude product menus change often. If a path above doesn't match, check `/plugin` and the help center.
- Nothing official confirms that a claude.ai skill stays active for a whole conversation. If it doesn't hold, use the Project fallback.
- Even always-on instructions drift over long chats. If replies start growing, re-run `/socratic-tutor` or start a fresh chat.

## License

MIT
