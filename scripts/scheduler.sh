#!/bin/bash
# Foreground scheduler of the container: runs nightly.sh once a day, at the hour
# NIGHTLY_HOUR (default 02, time of the container). It replaces cron, which
# cannot run without root.
HOUR=${NIGHTLY_HOUR:-02}
HEARTBEAT=/tmp/reviewer-stats.alive
last_run=""
while true; do
	touch "$HEARTBEAT"
	today=$(date +%Y%m%d)
	if [ "$(date +%H)" = "$HOUR" ] && [ "$last_run" != "$today" ]; then
		WORKDIR=/opt/reviewer-stats /opt/reviewer-stats/scripts/nightly.sh
		last_run=$today
	fi
	sleep 30
done
