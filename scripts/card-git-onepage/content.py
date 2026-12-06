"""Git in scripts and CI: running it without prompts, what to watch out
for, the plumbing that scripts should use and tested recipes, from the
Git 2.47.3 documentation in ~/Projects/zzz/docs/git. The typesetting
keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Git",
    "version": "2.47.3",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Git headless", "chapters": [
    {"title": "No prompts, no editors", "weight": 0, "blocks": [
        ("terms", [
            ("GIT_TERMINAL_PROMPT=0", "fail instead of asking for "
                                      "a password"),
            ("GIT_EDITOR=true", "accept every message as it is"),
            ("GIT_SEQUENCE_EDITOR", "a command that edits the "
                                    "list of rebase steps"),
            ("GIT_PAGER=cat", "no pager; or `git --no-pager`"),
            ("-c key=value", "one setting for one command"),
            ("-C dir", "run as if started in dir"),
        ]),
    ]},
    {"title": "A clean environment", "weight": 0.05, "blocks": [
        code("export GIT_CONFIG_GLOBAL=/dev/null",
             "export GIT_AUTHOR_NAME=ci \\",
             "  GIT_AUTHOR_EMAIL=ci@x.org",
             "export GIT_COMMITTER_NAME=ci \\",
             "  GIT_COMMITTER_EMAIL=ci@x.org"),
        ("text", "The same results on every machine: no user aliases, "
                 "hooks paths or `pull.rebase`. "
                 "`GIT_CONFIG_NOSYSTEM=1` skips `/etc/gitconfig` too."),
    ]},
    {"title": "Exit codes", "weight": 0.1, "blocks": [
        ("terms", [
            ("diff --quiet", "1 if there are changes; also "
                             "`--exit-code`"),
            ("show-ref --quiet", "1 if a ref does not exist"),
            ("merge-base --is-ancestor", "0 if A is in B's history"),
            ("config --get", "1 if the key is unset"),
            ("rev-parse --verify", "fails on a bad revision"),
        ]),
        ("text", "Errors and bad options exit with 128, an unknown "
                 "command with 1."),
    ]},
    {"title": "Clones for CI", "weight": 0.15, "blocks": [
        code("git clone --depth 1 \\",
             "  --branch v2.0 URL",
             "git clone --filter=blob:none URL",
             "git fetch --unshallow"),
        ("text", "`--depth 1` gives one commit, without history for "
                 "`describe` or `log`; `--filter=blob:none` fetches "
                 "file contents only when needed."),
    ]},
    {"title": "Hooks", "weight": 0.2, "blocks": [
        ("text", "Hooks in `.git/hooks` are not cloned. Keep them in a "
                 "tracked folder and point Git at it: "
                 "`git config core.hooksPath .githooks`. A hook that "
                 "exits non-zero stops the commit or push; "
                 "`--no-verify` skips it."),
    ]},
    {"title": "Credentials", "weight": 0.25, "blocks": [
        ("text", "In CI pass a token through the environment and a "
                 "credential helper, never inside the URL: it ends up "
                 "in `.git/config` and in logs. "
                 "`git config credential.helper 'cache --timeout=3600'` "
                 "keeps it in memory."),
    ]},
    {"title": "Help offline", "weight": 0.35, "blocks": [
        ("text", "`git help log`, `git log -h` for the short form, "
                 "`git help -g` for the guides: `gitrevisions`, "
                 "`gitglossary`, `giteveryday`."),
    ]},
    {"title": "Dubious ownership", "weight": 0.1, "blocks": [
        ("text", "Git refuses a repository owned by another user: root "
                 "in a container on your mounted folder gets \"fatal: "
                 "detected dubious ownership\". Run the container as "
                 "you, `--user \"$(id -u):$(id -g)\"`, or allow the "
                 "folder:"),
        code("git config --global --add \\",
             "  safe.directory /work"),
    ]},
    {"title": "SSH and tracing", "weight": 0.2, "blocks": [
        ("terms", [
            ("GIT_SSH_COMMAND", "`'ssh -i key -o BatchMode=yes'`"),
            ("GIT_TRACE=1", "every command Git runs"),
            ("GIT_TRACE_CURL=1", "the HTTP traffic, for auth trouble"),
            ("GIT_TRACE_PERFORMANCE", "how long each step takes"),
        ]),
    ]},
    {"title": "Submodules and sparse trees", "weight": 0.3, "blocks": [
        code("git submodule update --init \\",
             "  --recursive --depth 1",
             "git sparse-checkout set docs src",
             "git clone --mirror URL",
             "git push --mirror NEW_URL"),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Parse plumbing, not porcelain", "weight": 0, "blocks": [
        ("text", "The output of `git status` and `git branch` changes "
                 "between versions and languages. Scripts read the "
                 "stable forms:"),
        code("git status --porcelain=v2 -z",
             "git for-each-ref \\",
             "  --format='%(refname:short)' \\",
             "  refs/heads",
             "git ls-files -z",
             "git log --format='%h %s'"),
    ]},
    {"title": "Names with spaces", "weight": 0.05, "blocks": [
        ("text", "Git quotes unusual names: `čšž.txt` shows as "
                 "`\"\\304\\215\\305\\241…\"`. Use `-z` and read NUL-"
                 "separated output, or `-c core.quotePath=false` for "
                 "people."),
    ]},
    {"title": "Do not rewrite shared history", "weight": 0.05, "blocks": [
        ("text", "`commit --amend`, `rebase` and `reset` on pushed "
                 "commits break everyone else's copy. Use "
                 "`git revert` there; if you must force, "
                 "`push --force-with-lease`."),
    ]},
    {"title": "Lost commits", "weight": 0.1, "blocks": [
        code("git reflog",
             "git branch rescue HEAD@{2}"),
        ("text", "After a bad reset or rebase the commits are still "
                 "there for about 90 days."),
    ]},
    {"title": ".gitignore and tracked files", "weight": 0.1, "blocks": [
        ("text", "`.gitignore` affects only untracked files. To stop "
                 "tracking a committed one: `git rm --cached f`. "
                 "`git check-ignore -v f` tells which rule matched."),
    ]},
    {"title": "Detached HEAD", "weight": 0.15, "blocks": [
        ("text", "After `git checkout <hash>` new commits belong to "
                 "no branch. `git switch -c name` before working."),
    ]},
    {"title": "Big binaries", "weight": 0.15, "blocks": [
        ("text", ".xcf, .blend and video files stay in the history "
                 "forever, even after `git rm`. Keep them out, or use "
                 "git-lfs."),
    ]},
    {"title": "Line endings", "weight": 0.2, "blocks": [
        ("text", "`core.autocrlf input` on Linux; better, a tracked "
                 "`.gitattributes` with `* text=auto eol=lf` and "
                 "`*.png binary`, the same for everyone."),
    ]},
    {"title": "Rebase needs a clean tree", "weight": 0.25, "blocks": [
        ("text", "\"Please commit or stash them\": `git stash -u` "
                 "first, or `rebase --autostash`."),
    ]},
    {"title": "Good habits", "weight": 0.3, "blocks": [
        ("bullets", [
            "small commits; a summary line of 50 characters, a blank "
            "line, then details",
            "`git add -p` to commit only what belongs together",
            "`git pull --rebase`, or `pull.rebase true`",
            "`git switch` and `git restore` instead of `checkout`",
        ]),
    ]},
    {"title": "Conflicts", "weight": 0.2, "blocks": [
        ("text", "The markers `<<<<<<<`, `=======` and `>>>>>>>` show "
                 "both sides. `git checkout --ours f` or `--theirs f` "
                 "takes one whole side; `git merge --abort` or "
                 "`rebase --abort` goes back. `rerere.enabled` "
                 "remembers resolutions."),
    ]},
    {"title": "Stale remote branches", "weight": 0.25, "blocks": [
        ("text", "`origin/main` is only as new as the last fetch: "
                 "`git fetch --prune` before comparing with it. "
                 "`git push` does not send tags: `--follow-tags`."),
    ]},
    {"title": "Hidden local changes", "weight": 0.35, "blocks": [
        ("text", "`update-index --skip-worktree f` hides your edits "
                 "to a tracked file from `status`, and from you a "
                 "month later: `git ls-files -v | grep ^S`."),
    ]},
    {"title": "Renames that change case", "weight": 0.4, "blocks": [
        ("text", "On a case-insensitive disk `mv a.txt A.txt` changes "
                 "nothing Git sees: `git mv a.txt A.txt`."),
    ]},
]}

API = {"title": "Plumbing for scripts", "chapters": [
    {"title": "Where am I", "weight": 0, "blocks": [
        ("terms", [
            ("rev-parse --show-toplevel", "the root of the work tree"),
            ("rev-parse --abbrev-ref HEAD", "the branch name"),
            ("rev-parse --short HEAD", "the commit, short"),
            ("rev-parse --git-dir", "the `.git` folder"),
            ("rev-parse --is-inside-work-tree", "true, or fails"),
            ("describe --always --dirty", "`v1.2-3-gabc`, `-dirty`"),
        ]),
    ]},
    {"title": "Revisions", "weight": 0.05, "blocks": [
        ("terms", [
            ("HEAD~2", "two commits back; `HEAD^2` the second parent"),
            ("main..topic", "in topic, not in main"),
            ("main...topic", "in one of them, not in both"),
            ("@{u}", "the upstream branch"),
            ("HEAD@{1}", "where HEAD was before, from the reflog"),
            (":/fix", "the newest commit whose message has fix"),
            ("v1.0:path", "a file as it was in v1.0"),
        ]),
    ]},
    {"title": "Log formats", "weight": 0.1, "blocks": [
        code("git log --format='%h %an %cI %s'",
             "git log -1 --format=%cI",
             "git rev-list --count HEAD",
             "git log --name-only --format= \\",
             "  -- src/",
             "git shortlog -sn --no-merges"),
        ("text", "`%h` hash, `%an` author, `%cI` committer date in "
                 "ISO 8601, `%s` subject, `%b` body."),
    ]},
    {"title": "Objects", "weight": 0.15, "blocks": [
        code("git cat-file -t HEAD     # commit",
             "git cat-file -p HEAD^{tree}",
             "git show HEAD:README.md",
             "git hash-object -w f"),
    ]},
    {"title": "Changes", "weight": 0.2, "blocks": [
        code("git diff --name-only -z main...",
             "git diff --stat HEAD~1",
             "git diff --numstat",
             "git diff --cached --quiet"),
        ("text", "`--cached` compares the index with HEAD: is "
                 "anything staged?"),
    ]},
    {"title": "Refs and tags", "weight": 0.25, "blocks": [
        code("git for-each-ref \\",
             "  --sort=-creatordate \\",
             "  --format='%(refname:short)' \\",
             "  refs/tags | head -1",
             "git tag -a v1.2 -m 'v1.2'"),
        ("text", "the newest tag; an annotated tag carries a date and "
                 "author, which `describe` needs."),
    ]},
    {"title": "Work trees", "weight": 0.3, "blocks": [
        code("git worktree add ../hotfix main",
             "git worktree remove ../hotfix"),
        ("text", "A second checkout of the same repository: build or "
                 "test one branch while working on another."),
    ]},
    {"title": "Status, line by line", "weight": 0.2, "blocks": [
        code("1 .M N... 100644 100644 100644",
             "  <hash> <hash> f",
             "? new file"),
        ("text", "`--porcelain=v2`: `1` a changed file with its staged "
                 "and unstaged state (`.M`), `2` a rename, `u` a "
                 "conflict, `?` untracked, `!` ignored."),
    ]},
    {"title": "Search", "weight": 0.25, "blocks": [
        code("git grep -n -I 'TODO' -- '*.py'",
             "git grep -l --untracked x",
             "git log --all -- path/of/file"),
        ("text", "`git grep` searches only tracked files, fast; "
                 "`-I` skips binaries."),
    ]},
    {"title": "Remotes", "weight": 0.35, "blocks": [
        code("git ls-remote --tags origin",
             "git remote get-url origin",
             "git rev-parse @{u}"),
    ]},
    {"title": "Attributes", "weight": 0.4, "blocks": [
        code("*.sh      text eol=lf",
             "*.blend   binary",
             "tests/    export-ignore",
             "*.py      diff=python"),
        ("text", "`.gitattributes`, tracked and the same for all."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Fail when files changed", "weight": 0, "blocks": [
        code("./generate.sh",
             "git diff --exit-code ||",
             "  { echo 'run ./generate.sh';",
             "    exit 1; }",
             "test -z \\",
             "  \"$(git status --porcelain)\""),
        ("text", "the CI check that generated files are committed."),
    ]},
    {"title": "Find the bad commit", "weight": 0.05, "blocks": [
        code("git bisect start HEAD v1.0",
             "git bisect run ./test.sh",
             "git bisect reset"),
        ("text", "`test.sh` exits 0 for good, 1–127 for bad, 125 to "
                 "skip a commit."),
    ]},
    {"title": "Squash without an editor", "weight": 0.1, "blocks": [
        code("GIT_SEQUENCE_EDITOR=\\",
             "  \"sed -i '2,\\$s/^pick/fixup/'\" \\",
             "  git rebase -i --root"),
        ("text", "all commits into the first; `--autosquash` with "
                 "`commit --fixup=<hash>` does it for chosen ones."),
    ]},
    {"title": "Release archive", "weight": 0.15, "blocks": [
        code("git archive --format=tar.gz \\",
             "  --prefix=app-1.2/ \\",
             "  -o app-1.2.tar.gz v1.2"),
        ("text", "only tracked files; `export-ignore` in "
                 ".gitattributes leaves more out."),
    ]},
    {"title": "Every changed file", "weight": 0.2, "blocks": [
        code("git diff -z --name-only \\",
             "  --diff-filter=d main... |",
             "  xargs -0 -r ruff check"),
        ("text", "`--diff-filter=d` leaves out deleted files."),
    ]},
    {"title": "Who changed this line", "weight": 0.25, "blocks": [
        code("git blame -L 40,60 f.py",
             "git log -L 40,60:f.py",
             "git log -S 'old_name' --oneline"),
        ("text", "`-S` finds the commits that added or removed a "
                 "string."),
    ]},
    {"title": "Clean up", "weight": 0.3, "blocks": [
        code("git clean -ndx",
             "git branch --merged main |",
             "  grep -v main |",
             "  xargs -r git branch -d",
             "git gc --prune=now"),
        ("text", "`-n` shows what `clean -dx` would delete."),
    ]},
    {"title": "Version and changelog", "weight": 0.05, "blocks": [
        code("v=$(git describe --tags \\",
             "  --abbrev=0)",
             "git log --format='- %s' \\",
             "  --no-merges \"$v\"..HEAD"),
        ("text", "the last tag, and the subjects since it."),
    ]},
    {"title": "Undo, keep the changes", "weight": 0.1, "blocks": [
        code("git reset --soft HEAD~1",
             "git restore --staged f",
             "git restore f"),
        ("text", "uncommit; unstage; throw a file's changes away."),
    ]},
    {"title": "Patches by mail or file", "weight": 0.2, "blocks": [
        code("git format-patch -3 -o out/",
             "git am out/*.patch"),
        ("text", "keeps authors, dates and messages."),
    ]},
    {"title": "A folder into its own repo", "weight": 0.25, "blocks": [
        code("git subtree split -P lib \\",
             "  -b lib-only"),
        ("text", "a branch with only `lib/` and its history."),
    ]},
    {"title": "Most changed files", "weight": 0.3, "blocks": [
        code("git log --format= --name-only |",
             "  sort | uniq -c | sort -rn |",
             "  head"),
    ]},
    {"title": "Put work aside", "weight": 0.35, "blocks": [
        code("git stash push -u -m wip -- src/",
             "git stash list",
             "git stash pop"),
    ]},
]}

DOCUMENT = {
    "title": "Git headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
