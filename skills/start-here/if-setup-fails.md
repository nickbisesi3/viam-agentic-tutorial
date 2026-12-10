# If setup fails

Read this only when a setup check in `SKILL.md` fails. It holds the two fixes that take more than a line.

## If Viam isn't connected

The `list_organizations` tool isn't there. **The page is already open, and it stays the first thing they see.** Don't open the Viam app, a sign-in page or Viam's docs yourself. Find out which case it is first:

- **The server is configured, and its tools aren't in this session.** Your client lists the server, and you still can't call it. Two usual causes: it was added for a different folder than this session's, or after this session started. Say which, in a line, and go to "Restart".
- **The server needs a sign-in.** `tools mcp=needs_you:"Sign in when your agent asks"`. **You do:** sign in when your client asks, then tell me.
- **The server isn't configured at all.** Add it yourself, then restart.

### Add the server yourself

Try this before you ask the learner for anything. It's the one place most learners leave the chat, so leave them as little to do as you can.

1. **Add `https://app.viam.com/mcp` as a server named `viam`, for this folder,** if your client has a command for adding an MCP server, or keeps its servers in a file, and you can run commands or write files. Take the command or the file from your client's own help, never from a guess. `docs/CLIENTS.md` has a JSON entry and the commands this project has checked. The entry is an address and holds no key. Only for this folder: a change to every folder's setup needs the learner's yes first.
2. **Put what's left on the page:** `python3 scripts/companion.py use connect`. It lists adding the server, signing in and the restart, each with a button that copies what to paste. If you added the server, follow it with `need 1 done`.
3. **Say it in one bullet:** what you added and where, or that you couldn't, and that the rest is on their page.

Installing Viam's agentic kit is another way in, and it's the learner's choice: its README's install carries the same connection.

### Restart

A session loads its tools when it starts, so a new server shows up in the next one. Say that in one line.

1. Save progress with `Resume at: start-here, Setup`.
2. **You do:** sign in when your client opens a browser for it. With no Viam account, sign up first from the link on the page. In a group, accept the host's invitation too.
3. **Give the restart as a block they can copy,** last in the reply that sends them off. It's on the page too:

   ```text
   Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.
   ```

In the new session, read the progress file and come straight back here. Don't ask again for anything it holds. Record `left_chat` with `left` true, and a friction line that says which case it was.

## If Python can't verify certificates

On macOS, a Python installed from python.org doesn't use the system's root certificates until they're installed. Every SDK call and every helper script then fails with `CERTIFICATE_VERIFY_FAILED`, minutes into step 1. Check it in setup and fix it there:

1. Say what failed and that it's the Python install, not Viam.
2. Run `python3 -m pip install certifi`, then run SDK code with `SSL_CERT_FILE` set to the path that `python3 -m certifi` prints. Under the standing yes this is a safe action on their own computer: do it and say so.
3. Or, a **You do:** run the `Install Certificates.command` file in that Python's folder under Applications. It fixes it for every program.
4. Run the check again. Add a friction line.
