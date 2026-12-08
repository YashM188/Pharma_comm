# CORABUILD

Standing instructions for the Pharma Comm workspace, read at the start of
every build session.

## Open the page for the job

Take command names, flags and definition keys from the documentation, not
from memory. It is installed in this environment. Open the page for what you
are about to build or change, and read it before writing:

    iof-docs --page <path>            # the whole page
    iof-docs "<a few words>"          # search, when no row below fits

| To build or change | Open |
|---|---|
| an agent, or a skill | `03-building-solutions/01-agents-and-skills.md` |
| a command-line tool | `03-building-solutions/02-command-line-tools.md` |
| a data catalog, or a data connection | `03-building-solutions/03-grounding-in-data.md`, `07-reference/06-data-catalog.md` |
| an MCP server | `03-building-solutions/04-mcp-tools.md` |
| an external agent | `03-building-solutions/05-external-agents.md` |
| identity, credentials for a system, or access rules | `10-identity-and-access/01-overview.md` |
| a workflow | `03-building-solutions/06-workflows.md`, `07-reference/02-workflow-yaml.md` |
| a swarm | `03-building-solutions/07-swarms.md`, `07-reference/03-swarm-yaml.md` |
| a command's flags | `07-reference/01-cli.md` |
| an environment variable | `07-reference/07-environment-variables.md` |
| a failure you are seeing | `08-troubleshooting/01-common-failures.md` |

A lint checks a definition's shape, not whether what it names exists. Before
declaring a data source, a connection or a variable, confirm it on its page.

## Start from the evidence

Given a run id or a conversation id, read its record before changing the
definition that produced it. The findings name what to change.

    aicore forensics explain <run_id>                   # what happened, and where the time went
    aicore forensics quality <run_id> --complaint "..." # was the output grounded; what to change
    aicore forensics quality <run_id> --sharpen         # a clean run: what would make it better
    aicore forensics conversation <conversation_id>     # what a chat carried between turns

A record from another environment: `--pull` on `forensics explain` or
`forensics conversation` fetches it from storage first. A folder handed over
is read with `aicore forensics --dir <folder> explain <run_id>`. `--help` on
each command is current where this file may not be.

## What belongs here

- conventions this repository follows that a newcomer would not guess
- decisions already taken, with the constraint that forced each one
- anything that must not be done again, and why

Not transcripts, status, task lists, or anything true only today. Keep it
short enough to be read in full at the start of every session.

`aicore build` maintains this file. `/remember <note>` appends to **Notes**
below; the builder rewrites an entry when it is superseded rather than
leaving two that disagree.

## Notes
