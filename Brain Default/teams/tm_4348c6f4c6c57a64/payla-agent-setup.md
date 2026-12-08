# How my AI agents are set up

**The analysis, the calculator and the drafts were prepared with AI agents before this session.** During the session I can rerun the numbers, change the inputs and explain the decisions.

## The setup

I use Javis, an assistant platform running on my computer. This work was done in one group chat with three agents. Each has a written role, and they share a project brief and a folder.

| Agent | What it did on this assignment |
|---|---|
| Lifecycle Strategist (Claude model) | Planned the work, proposed the decisions, and drafted the campaign brief, email and session notes |
| Data Auditor (OpenAI model) | Checked the files, calculated the results, built the calculator and rechecked the brief's numbers |
| CRM Implementation Lead | Nothing. It did not work on this assignment |

The agents work in turns: one saves a file, and the next reads it.

## The rules they follow

1. The loan ledger decides results. The frontend conversion flag is only used as a check.
2. Compare with customers who got no offer, and count everyone assigned, including failed sends.
3. Keep attributed loans separate from loans the message caused.
4. Use the figures given in the assignment. Label assumptions, and don't invent loan terms or missing data.
5. Don't change the source files.
6. Ask for my approval before acting outside the group's workspace. Nothing was sent to customers.
7. Legal, Risk and the other owners sign off before anything launches.

## How the numbers were checked

- The Auditor calculated the key results in Python, then again in SQLite from the raw files. The two matched.
- It also tested changed inputs, including a PHP 300 margin, PHP 100 cashback and a 14-day window.
- The same agent ran both methods. That catches coding mistakes, but it could miss a wrong assumption, so the main formulas are simple enough to check by hand.

## What I decide

- Whether each claim goes to the CEO, and whether to scale either offer.
- Which channels to fund or test, and which campaign comes first.
- The conditions for starting a test, and the final go or no-go.

## What this can't tell us

- Whether the winback groups were properly randomized. No assignment record was supplied.
- Whether any single channel adds loans. None has its own holdout.
- Whether the email meets Philippine rules. Legal has to confirm that.
