#!/usr/bin/env bash
set -u

REPO_DIR="/home/iait-elm/Documents/pytone/A-MAZE-ing"
BRANCH="main"
INTERVAL=20000
LOG_FILE="$HOME/.local/share/git-autopush.log"

mkdir -p "$(dirname "$LOG_FILE")"
cd "$REPO_DIR" || {
    printf '[%s] Repo directory not found: %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$REPO_DIR" >> "$LOG_FILE"
    exit 1
}

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$LOG_FILE"
}

push_changes() {
    if [ -d ".git/rebase-merge" ] || [ -d ".git/rebase-apply" ] || [ -f ".git/MERGE_HEAD" ] || [ -f ".git/index.lock" ]; then
        log "Git operation in progress, skipping push."
        return
    fi

    if [ -z "$(git status --porcelain)" ]; then
        return
    fi

    git add -A

    if git diff --cached --quiet; then
        return
    fi

    local msg="final resault $(date '+%Y-%m-%d %H:%M:%S')"
    if git commit -m "$msg" >> "$LOG_FILE" 2>&1; then
        if git push origin "$BRANCH" >> "$LOG_FILE" 2>&1; then
            log "Pushed to origin/$BRANCH"
        else
            log "Push failed (check network/auth/remote changes)."
        fi
    fi
}

log "Watching $REPO_DIR on branch $BRANCH every ${INTERVAL}s (no sudo mode)..."

while true; do
    push_changes
    sleep "$INTERVAL"
done
