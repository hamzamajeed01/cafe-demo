# Git commands

Replace anything in `<angle brackets>` with your own value.

A change moves through four places:

    your files  --git add-->  staging area  --git commit-->  local history  --git push-->  GitHub

Nobody else sees your work until you push.

## Words to know

| Word | Meaning |
|---|---|
| Repo | A project folder that Git is tracking, with its full history |
| Commit | A saved snapshot of the project, with a message saying what changed |
| Hash | The ID of a commit, such as `7b125b1`. Use it where a command asks for `<commit>` |
| Staging area | The list of changes that will go into your next commit |
| Branch | A separate line of work, so you can change things without touching the main version |
| `main` | The main branch. It should always hold the working version |
| Merge | Bringing the work from one branch into another |
| Local and remote | Local is the copy on your computer. Remote is the copy on GitHub |
| `origin` | The short name for the GitHub copy you cloned from |
| `HEAD` | Where you are now, normally the latest commit on your branch. `HEAD~1` is the one before it |

## Set up (once per computer)

| Command | What it does |
|---|---|
| `git config --global user.name "<name>"` | Tells Git your name. It is shown on every commit you make, so people know who did the work. |
| `git config --global user.email "<email>"` | Tells Git your email. GitHub uses it to link your commits to your account. |
| `git config --global core.editor "code --wait"` | Makes Git open VS Code when it needs you to write a message. Otherwise it may open Vim, which is hard to close if you don't know it. |

## Get a repo

| Command | What it does |
|---|---|
| `git clone <url>` | Makes a full copy of a repo on your computer, in a new folder. You get the files and the whole history. You do this once per project. |
| `git init` | Starts tracking the folder you are in. Use it for a new project that is not on GitHub yet. |
| `git remote -v` | Shows the web address your repo uploads to and downloads from. Use it to check that you are connected to the right place. |

## See what is going on

None of these change anything, so you can run them at any time.

| Command | What it does |
|---|---|
| `git status` | Shows which branch you are on, which files you changed, and which are ready to commit. Run it whenever you are unsure. |
| `git diff` | Shows what you changed, line by line, in files you have not staged yet. `+` means added and `-` means removed. |
| `git diff --staged` | Shows what you have staged. This is exactly what your next commit will contain. |
| `git log --oneline` | Shows the history, newest first. Each line is one commit: its ID and its message. |
| `git log --oneline --graph --all` | Draws the history of all branches, so you can see where they split and where they joined. |
| `git show <commit>` | Opens one commit and shows who made it, when, and what it changed. |

Press `q` to leave a long log or diff.

## Save your work

| Command | What it does |
|---|---|
| `git add <file>` | Picks a file for your next commit. This is called staging. It lets you save some changes now and leave others for later. |
| `git add .` | Picks every change in this folder and the folders inside it. Run `git status` first, so you don't add something by mistake. |
| `git commit -m "<message>"` | Saves everything you staged as one step in the history. It is saved only on your computer until you push. Say what the change does in the message. |

## Share your work

| Command | What it does |
|---|---|
| `git push -u origin <branch>` | Uploads a new branch to GitHub for the first time. `-u` links your branch to the one on GitHub, so later you can type just `git push`. |
| `git push` | Uploads your new commits to GitHub, so others can see them. |
| `git fetch` | Checks GitHub for new commits and downloads them, but leaves your files alone. Use it to see what is new before you merge it. |
| `git pull` | Downloads new commits from GitHub and merges them into your branch. Do this before you start work each day. |

If push is rejected, someone pushed before you. Pull, then push again.
If pull says the branches are divergent, run `git pull --no-rebase` to merge the two.

## Branches

| Command | What it does |
|---|---|
| `git branch` | Lists the branches on your computer. The star marks the one you are on. |
| `git branch -a` | Lists those and the branches on GitHub. The GitHub ones start with `remotes/origin/`. |
| `git switch <branch>` | Moves you to another branch. The files in your folder change to match it. |
| `git switch -c <branch>` | Creates a new branch from where you are now and moves you to it. Do this before you start a new piece of work. |
| `git merge <branch>` | Brings the work from that branch into the one you are on. To merge into `main`, switch to `main` first. |
| `git branch -d <branch>` | Deletes a branch from your computer once its work is merged. Git refuses if the work is not merged yet, so you can't lose it by accident. |
| `git push origin --delete <branch>` | Deletes the branch from GitHub. Your own copy stays until you delete it too. |

`git checkout <branch>` and `git checkout -b <branch>` are the older forms of `git switch`. Both still work.

## Merge conflicts

A conflict happens when two branches change the same lines. Git can't tell which version you want, so it stops and marks the spot:

    <<<<<<< HEAD
    the version on your current branch
    =======
    the version on the branch you are merging
    >>>>>>> feature/greeting

To fix it:

1. Run `git status` to see which files have a conflict.
2. Open each file. Keep one version, the other, or a mix of both.
3. Delete the three marker lines.
4. Run the code to check that it works.
5. Run `git add <file>` to tell Git the file is fixed.
6. Run `git commit --no-edit` to finish the merge with the message Git wrote for you.

| Command | What it does |
|---|---|
| `git merge --abort` | Cancels the merge and puts your files back as they were before it. Use it if you get lost and want to start again. |
| `git checkout --ours <file>` | During a merge, keeps your branch's version of the whole file and ignores the other one. Then run `git add <file>`. |
| `git checkout --theirs <file>` | During a merge, keeps the other branch's version of the whole file and ignores yours. Then run `git add <file>`. |

## Undo

| Command | What it does | Safe after push? |
|---|---|---|
| `git restore <file>` | Throws away the changes you made to a file and have not staged. **You cannot get them back**, because Git never saved them. | Yes |
| `git restore --staged <file>` | Takes a file out of the next commit. Your changes stay in the file. Use it when you added something by mistake. | Yes |
| `git commit --amend -m "<message>"` | Replaces your last commit with a new one. Use it to fix a wrong message, or to include a file you forgot (stage it first). | No |
| `git revert <commit>` | Makes a new commit that does the opposite of an old one. The old commit stays in the history, so nobody else is affected. | Yes |
| `git reset --soft HEAD~1` | Takes back your last commit but keeps its changes, staged and ready to commit again. | No |
| `git reset --hard HEAD~1` | Takes back your last commit and throws its changes away. **It also wipes uncommitted changes** in files Git is tracking. | No |

"No" means it rewrites history that other people may already have. On a shared branch, use `git revert`.

## Put work aside

| Command | What it does |
|---|---|
| `git stash` | Puts your unfinished changes away and gives you clean files. Use it when you must switch branches but are not ready to commit. |
| `git stash -u` | Does the same, and also puts away brand new files that Git is not tracking yet. |
| `git stash list` | Shows everything you have put away, newest first. |
| `git stash pop` | Brings back the newest changes you put away and removes them from the list. |

## More powerful commands

You will not need these every day.

| Command | What it does |
|---|---|
| `git reflog` | Shows every place you have been on this computer, even commits that were deleted. Use it to find lost work, then go back to it with its ID. |
| `git cherry-pick <commit>` | Copies one commit from another branch onto yours. Use it when you need one fix but not the whole branch. |
| `git blame <file>` | Shows who last changed each line, when, and in which commit. Use it to find out who to ask about some code. |
| `git log -S "<text>"` | Searches the history for commits that added or removed some text. Use it to find when a line appeared or went missing. |
| `git rebase main` | Moves your branch's commits so they start from the latest `main`. The history becomes one straight line, with no merge commit. |
| `git rebase -i HEAD~3` | Opens a list of your last 3 commits, so you can join them, reorder them, reword them or remove them. Use it to tidy up before you share. |
| `git bisect start` | Helps you find the commit that caused a bug. You mark one good and one bad commit, and Git keeps giving you the middle one to test until only the cause is left. |
| `git worktree add <folder> <branch>` | Opens another branch in a second folder, so you can work on two branches at once without switching. |
| `git tag <name>` | Puts a label, such as `v1.0`, on a commit. Teams use it to mark releases. |
| `git push --force-with-lease` | Replaces the branch on GitHub with yours, for example after a rebase. It stops if GitHub has commits you have not downloaded. |

Rebase rewrites commits. Only use it on a branch that nobody else is working on.
