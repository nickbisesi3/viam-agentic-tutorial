# If setup fails

Read this only when a setup check in `SKILL.md` fails. It holds the two fixes that take more than a line.

## If Viam isn't connected

The `list_organizations` tool isn't there. **The page is already open, and it stays the first thing they see.** Don't open the Viam app, a sign-in page or Viam's docs yourself. Mark it on the checklist with `tools mcp=needs_you:"<the one thing they do>"`, and put each step that's theirs on the page:

`python3 scripts/companion.py update '{"needs_you": [{"title": "Sign in to Viam", "detail": "It opens in a new tab.", "url": "https://app.viam.com/", "label": "Open the Viam app"}]}'`

Find out which case it is before you send the learner anywhere:

- **The server is configured, and its tools aren't in this session.** Your client lists the server, and you still can't call it. Two usual causes: the server was added for a different folder than the one this session is in, or it was added after this session started. Say which, in a line. Fix it first: add the server for this folder, or have the learner open a new session in the repo's folder. Nothing else in setup matters until this works.
- **The server needs a sign-in.** **You do:** sign in when your client asks, then tell me.
- **The server isn't configured at all.** Steps below.

This is the one place most learners leave the chat. Say what's coming and how they get back.

1. If the kit's README has an install section for your client, offer that first: the kit carries the connection to `https://app.viam.com/mcp` as well as its skills, so one install and one new session give both. Otherwise, if your client keeps its MCP servers in a file or has a command for adding one, and you can write files or run commands, offer to add `https://app.viam.com/mcp` yourself, for this folder. `docs/CLIENTS.md` has the general steps, a JSON entry, and one command for one client.
2. **You do:** sign in when your client opens a browser for it. With no Viam account, sign up first from the link on the page. In a group, accept the invitation to the host's organization too.
3. Say in one line why a new session is needed: an agent loads its tools when a session starts, so the new server shows up next time.
4. Save progress with `Resume at: start-here, Setup`, and give them the resume line before they leave: `Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.`

In the new session, read the progress file and come straight back here. Don't ask again for anything it holds. Record `left_chat` with `left` true, and a friction line that says which case it was.

## If Python can't verify certificates

On macOS, a Python installed from python.org doesn't use the system's root certificates until they're installed. Every SDK call and every helper script then fails with `CERTIFICATE_VERIFY_FAILED`, minutes into step 1. Check it in setup and fix it there:

1. Say what failed and that it's the Python install, not Viam.
2. Run `python3 -m pip install certifi`, then run SDK code with `SSL_CERT_FILE` set to the path that `python3 -m certifi` prints. Under the standing yes this is a safe action on their own computer: do it and say so.
3. Or, a **You do:** run the `Install Certificates.command` file in that Python's folder under Applications. It fixes it for every program.
4. Run the check again. Add a friction line.
