# Operations
## Restart
Log in to the stats server and run the nightly script by hand:
```bash
sudo -u stats /opt/reviewer-stats/scripts/nightly.sh
```
## Container
The container runs as a normal user, so it has no cron: `scripts/scheduler.sh` runs `nightly.sh` once a day, at the hour `NIGHTLY_HOUR` (default 02, time of the container).
## Known issues
* The export fails when the code host is in maintenance.
* The pulls file in /tmp is never cleaned.
Dashboards: [old dashboards](http://dashboards.internal/reviewer-stats)
