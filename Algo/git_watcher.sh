
#!/bin/bash

REPO="/home/iait-elm/Documents/pytone/A-MAZE-ing/Algo"
INTERVAL=30

cd "$REPO" || exit 1

echo "Git Auto Watcher started..."
echo "Repository: $REPO"

while true
do
    if [[ -n "$(git status --porcelain)" ]]; then
        echo "Changes detected!"

        git add -A

        if git commit -m "Auto commit: $(date '+%Y-%m-%d %H:%M:%S')"; then
            git push
        fi
    fi

    sleep "$INTERVAL"
done
