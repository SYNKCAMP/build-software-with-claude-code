# Use this kit in a GitHub Codespace

Use this page only if you can't install software on your laptop. Every chapter shows the laptop steps. In a Codespace, the steps are the same after setup.

A Codespace is a computer in your browser, run by GitHub. A free GitHub account gets about 60 hours a month on the default size. This plan needs about 20 to 25 hours. GitHub bills your own account, not synkup.

## Set up

1. Sign in to GitHub.
2. Open https://github.com/SYNKCAMP/build-software-with-claude-code.
3. Click **Code**, then the **Codespaces** tab, then **Create codespace on main**.
4. Wait 1 to 2 minutes. The Codespace installs Python and the packages in `requirements.txt`.
5. In the terminal at the bottom, install Claude Code:

   ```
   curl -fsSL https://claude.ai/install.sh | bash
   ```

6. Run `claude`. The browser can't open inside a Codespace, so sign in this way:
   1. Press `c` to copy the sign-in link.
   2. Paste the link into a new browser tab and sign in with your Claude account.
   3. Copy the code the page shows.
   4. Paste it in the terminal at "Paste code here if prompted", then press Enter.
7. Run `python -m pytest -q`. You see `2 failed, 8 passed`. Chapter 11 fixes the 2 failures.

## When you finish for the day

Click **Codespaces** at the bottom left, then **Stop Current Codespace**. A stopped Codespace keeps your files and uses no hours.
