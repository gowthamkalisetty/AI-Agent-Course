Git Troubleshooting Commands
1. Check Current Status
Shows:

Modified files
Untracked files
Pending commits
    git status
Most-used Git command.

2. See Current Branch
    git branch
Example Output:

* main
The * indicates the current branch.

3. See Branch Details
    git branch -vv
Shows:

Current branch
Last commit
Tracking information
4. View Remote Repository
    git remote -v
Example:

origin https://github.com/user/repo.git (fetch)
origin https://github.com/user/repo.git (push)
5. Check Commit History
    git log
Compact version:

    git log --oneline
Example:

4224ff4 Initial commit
6. Undo git add
Accidentally added files?

    git reset
Unstages files.

7. Remove Single File From Staging
    git reset filename.py
Example:

git reset secret_file.py
8. Discard Local Changes
WARNING:

Removes changes permanently.

    git checkout -- filename.py
Example:

git checkout -- chatbot_v2.py
9. See File Differences
git diff
Shows:

Old Code
↓
New Code
before commit.

10. Verify Remote Connection
git remote -v
If push fails, check this first.

11. Reconnect Remote Repository
Remove old remote:

git remote remove origin
Add new remote:

git remote add origin https://github.com/USER/REPO.git
12. Push Again
If push failed:

git push origin main
13. Pull Latest Changes
git pull
Downloads updates from GitHub.

14. Check Git Configuration
git config --global --list
Shows:

user.name
user.email
15. Verify Git Installation
git --version
Example:

git version 2.56.1.windows.2
16. Check Current Folder
Before running Git commands:

cd
or

dir
Ensure you're inside:

AI-Agent-Course
17. Common Daily Workflow
Check changes:

git status
Add:

git add .
Commit:

git commit -m "Day 11 progress"
Push:

git push origin main
18. "Nothing to Commit"
Message:

nothing to commit, working tree clean
Meaning:

✅ Everything already committed.

Not an error.

19. "git is not recognized"
Problem:

'git' is not recognized
Fix:

Install Git
Reopen terminal
Verify PATH
Check:

git --version
20. First Debugging Checklist
When Git misbehaves:

git --version
git status
git branch -vv
git remote -v
git log --oneline
These 5 commands solve most beginner Git problems.


To resolve merge conflicts

git status
git diff
git log --oneline
git merge --abort