FROM ubuntu:26.04

# Reason of the hadolint exception (DL3008): the Ubuntu package versions change
# with every security update, so they are not pinned. The base image is pinned
# by its tag instead.
# hadolint ignore=DL3008
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 mailutils \
    && rm -rf /var/lib/apt/lists/*

COPY . /opt/reviewer-stats

# cron needs root, so the container runs scripts/scheduler.sh as a normal user
RUN useradd --system --create-home --uid 10001 stats \
    && mkdir -p /opt/reviewer-stats/exports /opt/reviewer-stats/results \
    && chown -R 10001:10001 /opt/reviewer-stats
USER 10001

HEALTHCHECK --interval=1m --timeout=5s CMD ["bash", "-c", "test -n \"$(find /tmp/reviewer-stats.alive -mmin -2)\""]

CMD ["/opt/reviewer-stats/scripts/scheduler.sh"]
