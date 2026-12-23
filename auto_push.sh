#!/usr/bin/env bash
set -u

REPO_DIR="/home/ilyass/A-maze-ing"
BRANCH="main"
DEBOUNCE_SECONDS=5
LOG_FILE="$HOME/.local/share/git-autopush.log"

mkdir -p "$(dirname "$LOG_FILE")"
cd "$REPO_DIR" || {
    printf '[%s] Repo directory not found: %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$REPO_DIR" >> "$LOG_FILE"
    exit 1
}

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$LOG_FILE"
}

if ! command -v inotifywait >/dev/null 2>&1; then
    log "ERROR: inotifywait is not installed (install inotify-tools)."
    exit 1
fi

push_changes() {
    if [ -d ".git/rebase-merge" ] || [ -d ".git/rebase-apply" ] || [ -f ".git/MERGE_HEAD" ] || [ -f ".git/index.lock" ]; then
        log "Git operation or lock in progress, skipping push."
        return
    fi

    git add -A

    if git diff --cached --quiet; then
        return
    fi

    local msg="auto: update $(date '+%Y-%m-%d %H:%M:%S')"
    if git commit -m "$msg" >> "$LOG_FILE" 2>&1; then
        if git push origin "$BRANCH" >> "$LOG_FILE" 2>&1; then
            log "Pushed to origin/$BRANCH"
        else
            log "Push failed (check network/auth/remote changes)."
        fi
    fi
}

log "Watching $REPO_DIR on branch $BRANCH..."

last_event_ts=0
pending=0

while IFS= read -r _line; do
    last_event_ts=$(date +%s)
    pending=1

    # انتظر هدوء التعديلات لمدة DEBOUNCE_SECONDS قبل الدفع
    while [ "$pending" -eq 1 ]; do
        now=$(date +%s)
        elapsed=$((now - last_event_ts))
        if [ "$elapsed" -ge "$DEBOUNCE_SECONDS" ]; then
            push_changes
            pending=0
        else
            # تحقق إذا وردت أحداث جديدة خلال فترة الانتظار
            if read -r -t 1 _more; then
                last_event_ts=$(date +%s)
            fi
        fi
    done
done < <(
    inotifywait -m -r -e close_write,create,delete,moved_to,moved_from \
        --exclude '(^|/)\.git(/|$)|\.swp$|\.tmp$|~$' \
        "$REPO_DIR" 2>>"$LOG_FILE"
)