# If setup fails

Read this only when a setup check in `SKILL.md` fails. It holds the two fixes that take more than a line.

## If Viam isn't connected

Viam's tools aren't in your tool list, or `list_organizations` isn't there. **Nothing stops for this but calls to Viam.** The page stays open, and this session still gets the nickname, the standing yes, the project and the path. Don't open the Viam app, a sign-in page or Viam's docs yourself. Which case is it?

- **Configured, and its tools aren't in this session.** Your client lists the server and you can't call it: it was added for another folder, or after this session started. It needs only the restart, below.
- **Needs a sign-in.** `tools mcp=needs_you:"Sign in when your agent asks"`. **You do:** sign in when your client asks, then tell me.
- **Not configured.** Add it yourself.

### Add the server yourself, if you can run a command or write a file

1. **Find your client's way:** its command for adding an MCP server (try its `mcp add --help`), or the file it keeps servers in. `docs/CLIENTS.md` has the commands this project has checked, and a JSON entry. The server is named `viam`, at `https://app.viam.com/mcp`.
2. **For this folder alone: add it now,** and say what you added.
3. **For every folder, where that's all your client has: it needs their yes.** Say so in the first reply, before the ask: "With your yes to the rule, I'll add Viam's server to this app's settings myself: one entry, an address and no key." Add it when the yes comes.
4. **Put what's left on the page:** `python3 scripts/companion.py use connect`, then `need 1 done` once the server is in. If your client has a sign-in command for a server, run it: it opens their browser, and they sign in. Never type their email, password or a code.
5. **Only if you couldn't add it,** give them your client's exact command as a block to copy.

### Keep going, then restart

A session loads its tools when it starts, so Viam's show up in the next one. Don't send the learner off yet:

1. Ask for the nickname and the standing yes, set the project and lay out the path (`project-and-path.md`). You can't list their organization yet: ask where they're starting from, and check it after the restart.
2. Start what step 1 needs on this computer.
3. Save progress with `Resume at:` the first thing that needs Viam.
4. **Then give the restart as a block they can copy,** last in that reply, with this folder's full path in it so it works in a chat opened anywhere. It's on the page too:

   ```text
   Work in the folder <full path>. Read AGENTS.md and .learner/progress.md there, then carry on from where we stopped.
   ```

In the new session, read the progress file and carry on, asking again for nothing it holds. Record `left_chat` with `left` true, and a friction line that says which case it was.

## If Python can't verify certificates

On macOS, a Python installed from python.org doesn't use the system's root certificates until they're installed. Every SDK call and every helper script then fails with `CERTIFICATE_VERIFY_FAILED`, minutes into step 1. Check it in setup and fix it there:

1. Say what failed and that it's the Python install, not Viam.
2. Run `python3 -m pip install certifi`, then run SDK code with `SSL_CERT_FILE` set to the path that `python3 -m certifi` prints. Under the standing yes this is a safe action on their own computer: do it and say so.
3. Or, a **You do:** run the `Install Certificates.command` file in that Python's folder under Applications. It fixes it for every program.
4. Run the check again. Add a friction line.
