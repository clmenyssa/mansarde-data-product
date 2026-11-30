#!/bin/bash
# Deploy the branch production when GitHub has a new commit on it. Cron runs this script every 5 minutes.
cd /home/ubuntu/mansarde-data-product || exit 1

git fetch --quiet origin production

# Nothing to do when the server already runs the last tested commit
if [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/production)" ]; then
    exit 0
fi

git merge --quiet --ff-only origin/production
docker compose up -d --build
echo "$(date -u '+%Y-%m-%d %H:%M') deployed $(git log -1 --format='%h %s')"
