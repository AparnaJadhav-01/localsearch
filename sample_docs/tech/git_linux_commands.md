# Git & Linux Command Reference

## GIT

### Setup
```bash
git config --global user.name "Your Name"
git config --global user.email "you@email.com"
git config --global core.editor "code --wait"   # VS Code as editor
```

### Daily Workflow
```bash
git status                          # check what's changed
git add .                           # stage all changes
git add filename.py                 # stage specific file
git commit -m "feat: add search API endpoint"
git push origin main

git pull origin main                # pull latest
git fetch --all                     # fetch without merging
```

### Branching
```bash
git branch                          # list branches
git branch feature/search-module   # create branch
git checkout feature/search-module # switch branch
git checkout -b feature/new        # create and switch
git merge feature/search-module    # merge into current
git branch -d feature/search-module # delete branch
git push origin --delete branch-name # delete remote branch
```

### Undoing Things
```bash
git restore filename.py             # discard unstaged changes
git restore --staged filename.py   # unstage a file
git reset HEAD~1                    # undo last commit (keep changes)
git reset --hard HEAD~1             # undo last commit (discard changes)
git revert abc1234                  # create new commit that undoes abc1234
```

### Stashing
```bash
git stash                           # save work in progress
git stash pop                       # restore stashed changes
git stash list                      # see all stashes
git stash drop stash@{0}            # delete a stash
```

### Log & Diff
```bash
git log --oneline --graph           # compact visual log
git log --author="Aparna"          # filter by author
git diff                            # unstaged changes
git diff --staged                   # staged changes
git show abc1234                    # show a specific commit
```

### Remote
```bash
git remote -v                       # list remotes
git remote add origin <url>
git push -u origin main             # first push
git clone <url>
git clone <url> my-folder-name
```

### Tags
```bash
git tag v1.0.0                      # create tag
git push origin v1.0.0              # push tag
git tag -d v1.0.0                   # delete local tag
```

---

## LINUX / BASH

### Navigation
```bash
pwd                                 # print working directory
ls -la                              # list with hidden files + details
cd ~                                # go home
cd -                                # go back to previous directory
find . -name "*.py"                 # find files by name
find . -type f -mtime -1            # files modified in last 1 day
```

### File Operations
```bash
cp file.txt backup.txt              # copy
cp -r folder/ backup/               # copy directory
mv old.txt new.txt                  # rename / move
rm file.txt                         # delete file
rm -rf folder/                      # delete directory (careful!)
mkdir -p a/b/c                      # create nested dirs
touch newfile.txt                   # create empty file
```

### Viewing Files
```bash
cat file.txt                        # print file
less file.txt                       # scroll through file (q to quit)
head -20 file.txt                   # first 20 lines
tail -20 file.txt                   # last 20 lines
tail -f logfile.txt                 # follow log file live
wc -l file.txt                      # count lines
```

### Search
```bash
grep "search term" file.txt         # search in file
grep -r "search term" ./folder      # search recursively
grep -i "case insensitive" file.txt
grep -n "show line numbers" file.txt
grep -v "exclude this" file.txt     # invert match
```

### Permissions
```bash
chmod 755 script.sh                 # rwxr-xr-x
chmod 600 private.pem               # rw-------
chmod +x script.sh                  # add execute
chown user:group file.txt
```

### Process Management
```bash
ps aux                              # list all processes
ps aux | grep python                # find python processes
kill 1234                           # kill by PID
kill -9 1234                        # force kill
top                                 # live process monitor
htop                                # better process monitor
nohup python app.py &               # run in background
```

### Networking
```bash
curl http://localhost:5000/status   # HTTP GET
curl -X POST http://localhost:5000/index
curl -X POST -H "Content-Type: application/json" \
     -d '{"path": "/home/user/file.txt"}' \
     http://localhost:5000/open

ping google.com
netstat -tlnp                       # listening ports
ss -tlnp                            # modern alternative
lsof -i :5000                       # what's using port 5000
```

### Environment Variables
```bash
export SEARCH_ROOT=~/Documents      # set variable
echo $SEARCH_ROOT                   # read variable
env                                 # list all env vars
unset SEARCH_ROOT                   # remove variable

# In .bashrc or .zshrc (permanent):
echo 'export SEARCH_ROOT=~/Documents' >> ~/.bashrc
source ~/.bashrc
```

### Disk & System
```bash
df -h                               # disk usage
du -sh folder/                      # folder size
free -h                             # memory usage
uname -a                            # system info
uptime
```

### SSH
```bash
ssh user@server-ip
ssh -i ~/.ssh/key.pem user@server-ip
scp file.txt user@server:/remote/path/     # copy to server
scp user@server:/remote/file.txt ./local/  # copy from server
```

---

## USEFUL ALIASES (add to ~/.bashrc)

```bash
alias ll='ls -la'
alias gs='git status'
alias ga='git add .'
alias gc='git commit -m'
alias gp='git push'
alias gl='git log --oneline --graph'
alias py='python3'
alias activate='source venv/bin/activate'
alias serve='python -m http.server 8000'
```
