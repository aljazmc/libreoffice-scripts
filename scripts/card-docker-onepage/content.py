"""Docker for headless jobs: running containers from scripts, what to
watch out for, Dockerfile and Compose and tested recipes, from the Docker
29.9.2 documentation in ~/Projects/zzz/docs/docker, tested with Docker
29.10.1. The typesetting keeps what fits into one page, the most
important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Docker",
    "version": "29.9.2",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running containers headless", "chapters": [
    {"title": "A one-off job", "weight": 0, "blocks": [
        code("docker run --rm \\",
             "  --user \"$(id -u):$(id -g)\" \\",
             "  -v \"$PWD:/work\" -w /work \\",
             "  aljazmc/node-alpine \\",
             "  node build.mjs"),
        ("text", "`--rm` removes the container afterwards, `--user` "
                 "makes new files yours, the bind mount brings the "
                 "folder in. The exit status is the job's."),
    ]},
    {"title": "Options of run", "weight": 0.05, "blocks": [
        ("terms", [
            ("-d, --name n", "in the background, with a name"),
            ("-it", "interactive with a terminal; not in CI"),
            ("-e K=V", "a variable; `--env-file .env` many"),
            ("-p 127.0.0.1:8080:80", "a port, for this machine only"),
            ("-v vol:/data", "a named volume; `-v \"$PWD:/w\"` a "
                             "folder"),
            ("--init", "a small init as PID 1: signals work"),
            ("--network n", "join a user-defined network"),
            ("--memory 512m", "and `--cpus 1.5`: limits"),
            ("--restart unless-stopped", "for services"),
            ("--entrypoint sh", "replace the image's entrypoint"),
        ]),
    ]},
    {"title": "Exit codes", "weight": 0.1, "blocks": [
        ("terms", [
            ("0", "the main process succeeded"),
            ("125", "docker itself failed: a bad option"),
            ("126, 127", "the command cannot run, or is missing"),
            ("137", "killed: 128+9, `docker stop` timeout or OOM"),
            ("143", "128+15: stopped by TERM, as it should"),
        ]),
    ]},
    {"title": "Look inside", "weight": 0.1, "blocks": [
        code("docker logs -f --tail 50 app",
             "docker exec -it app sh",
             "docker inspect -f \\",
             "  '{{.State.ExitCode}}' app",
             "docker stats --no-stream",
             "docker events --since 10m"),
    ]},
    {"title": "Compose", "weight": 0.15, "blocks": [
        code("docker compose up -d --build",
             "docker compose logs -f web",
             "docker compose run --rm web \\",
             "  npm test",
             "docker compose down -v"),
        ("text", "`down -v` removes the volumes too: the data goes."),
    ]},
    {"title": "Build", "weight": 0.2, "blocks": [
        code("docker build -t app:1.2 .",
             "docker buildx build \\",
             "  --platform \\",
             "  linux/amd64,linux/arm64 \\",
             "  -t user/app:1.2 --push ."),
        ("text", "Docker 29 builds with BuildKit; buildx makes images "
                 "for several platforms."),
    ]},
    {"title": "Versions here", "weight": 0.35, "blocks": [
        ("text", "Docker 29.10.1, Compose 5.8.1, Buildx 0.39.1; "
                 "`docker version`, `docker compose version`."),
    ]},
    {"title": "Networks", "weight": 0.2, "blocks": [
        code("docker network create app-net",
             "docker run -d --name db \\",
             "  --network app-net postgres:19.0",
             "docker run --rm \\",
             "  --network app-net \\",
             "  app:1.2 # reaches db:5432"),
        ("text", "On a user-defined network containers find each "
                 "other by name; Compose makes one per project."),
    ]},
    {"title": "Another host", "weight": 0.25, "blocks": [
        code("DOCKER_HOST=ssh://me@server \\",
             "  docker ps",
             "docker context create srv \\",
             "  --docker host=ssh://me@server"),
    ]},
    {"title": "Who may run docker", "weight": 0.3, "blocks": [
        ("text", "Membership in the `docker` group equals root: a "
                 "container can mount `/` and change anything. Give it "
                 "only to people who may be root."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "PID 1 and signals", "weight": 0, "blocks": [
        ("text", "`sh -c 'sleep 100'` as PID 1 ignores TERM: "
                 "`docker stop` waited 10 s and killed it, exit 137. "
                 "With `--init` it stopped at once, exit 143. Use the "
                 "exec form, `CMD [\"node\", \"app.js\"]`, and handle "
                 "TERM in the app."),
    ]},
    {"title": "Secrets stay in layers", "weight": 0.05, "blocks": [
        ("text", "`ARG`, `ENV` and `RUN` values are in the image's "
                 "history for anyone who pulls it. Mount them for one "
                 "step:"),
        code("RUN --mount=type=secret,id=npm \\",
             "  NPM_TOKEN=$(cat \\",
             "    /run/secrets/npm) npm ci",
             "docker build \\",
             "  --secret id=npm,env=NPM_TOKEN ."),
    ]},
    {"title": "Deleted files stay too", "weight": 0.05, "blocks": [
        ("text", "A file removed in a later `RUN` is still in the "
                 "earlier layer. Download, use and delete in one "
                 "`RUN`, or build in a stage you throw away."),
    ]},
    {"title": "The build cache", "weight": 0.1, "blocks": [
        ("text", "`COPY . .` before installing dependencies reinstalls "
                 "them on every change. Copy the manifests first, the "
                 "sources last. Without `.dockerignore` `.env`, `.git` "
                 "and `node_modules` go in too."),
    ]},
    {"title": "localhost is the container", "weight": 0.1, "blocks": [
        ("text", "Inside a container `localhost` is itself. Other "
                 "containers by service name; the host via "
                 "`--add-host=host.docker.internal:host-gateway` "
                 "(172.17.0.1 here)."),
    ]},
    {"title": "Root-owned files", "weight": 0.15, "blocks": [
        ("text", "A container that runs as root leaves root-owned "
                 "files in your bind mount: `--user \"$(id -u):$(id "
                 "-g)\"`, or `USER` in the image."),
    ]},
    {"title": "Data dies with the container", "weight": 0.15,
     "blocks": [
        ("text", "The writable layer goes with `docker rm`. Keep "
                 "data in volumes or bind mounts."),
    ]},
    {"title": "Ports are public", "weight": 0.2, "blocks": [
        ("text", "`-p 8080:80` listens on `0.0.0.0` and `[::]`, past "
                 "ufw's rules: `-p 127.0.0.1:8080:80` for this machine "
                 "only."),
    ]},
    {"title": "Smaller traps", "weight": 0.25, "blocks": [
        ("bullets", [
            "`RUN cd /app` and `RUN export X=1` last one step: "
            "`WORKDIR`, `ENV`.",
            "A container lives as long as its main process.",
            "Exit 137 with `OOMKilled=true`: the memory limit.",
            "`latest` is just a tag: pin versions or digests.",
        ]),
    ]},
    {"title": "Hardened runs", "weight": 0.3, "blocks": [
        code("docker run --rm --read-only \\",
             "  --tmpfs /tmp --cap-drop ALL \\",
             "  --security-opt \\",
             "    no-new-privileges \\",
             "  --pids-limit 100 --memory 256m \\",
             "  image"),
    ]},
    {"title": "Time zones", "weight": 0.25, "blocks": [
        ("text", "Containers run in UTC. `-e TZ=Europe/Ljubljana` "
                 "changed nothing in Alpine: it needs the `tzdata` "
                 "package in the image."),
    ]},
    {"title": "Logs that fill the disk", "weight": 0.3, "blocks": [
        ("text", "The default `json-file` logs grow without end: "
                 "`--log-opt max-size=10m --log-opt max-file=3`, or "
                 "the same in `daemon.json`."),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "exec-form `CMD`, `--init`, TERM handled",
            "secrets mounted, never in `ARG` or `ENV`",
            "`.dockerignore`; manifests before sources",
            "multi-stage, non-root `USER`, `HEALTHCHECK`",
            "ports on 127.0.0.1 unless public on purpose",
            "named, labelled resources; prune regularly",
        ]),
    ]},
]}

API = {"title": "Dockerfile and Compose", "chapters": [
    {"title": "A multi-stage Dockerfile", "weight": 0, "blocks": [
        code("FROM node:26-alpine AS build",
             "WORKDIR /app",
             "COPY package*.json ./",
             "RUN npm ci",
             "COPY . .",
             "RUN npm run build",
             "",
             "FROM node:26-alpine",
             "WORKDIR /app",
             "COPY --from=build /app/dist dist",
             "USER node",
             "HEALTHCHECK CMD wget -qO- \\",
             "  localhost:3000/health || exit 1",
             "CMD [\"node\", \"dist/main.js\"]"),
        ("text", "Only the last stage ships: no compilers, no "
                 "sources."),
    ]},
    {"title": "Instructions", "weight": 0.05, "blocks": [
        ("terms", [
            ("FROM img AS n", "a base image; names a stage"),
            ("RUN", "a build step; `--mount=type=cache` for caches"),
            ("COPY", "files in; `--chown`, `--from=stage`"),
            ("ARG, ENV", "at build time; in the image"),
            ("WORKDIR", "the folder of later steps"),
            ("USER", "who runs the rest"),
            ("EXPOSE", "documents a port; publishes nothing"),
            ("ENTRYPOINT", "the program; `CMD` its default arguments"),
            ("HEALTHCHECK", "makes `docker ps` show healthy"),
            ("LABEL", "`org.opencontainers.image.source=…`"),
        ]),
    ]},
    {"title": "Format output", "weight": 0.2, "blocks": [
        code("docker ps --format \\",
             "  '{{.Names}}\\t{{.Status}}'",
             "docker inspect -f \\",
             "  '{{.State.OOMKilled}}' app",
             "docker image ls --format json"),
        ("text", "Go templates, or JSON for `jq`."),
    ]},
    {"title": "compose.yaml", "weight": 0.1, "blocks": [
        code("services:",
             "  web:",
             "    build: .",
             "    ports: [\"127.0.0.1:3000:3000\"]",
             "    environment:",
             "      DB_HOST: db",
             "    depends_on:",
             "      db:",
             "        condition: service_healthy",
             "  db:",
             "    image: postgres:19.0",
             "    volumes:",
             "      - data:/var/lib/postgresql",
             "    healthcheck:",
             "      test: [\"CMD\", \"pg_isready\"]",
             "volumes:",
             "  data:"),
    ]},
    {"title": ".dockerignore", "weight": 0.1, "blocks": [
        code(".git",
             ".env*",
             "node_modules",
             "dist",
             "**/*.log"),
        ("text", "Leaves them out of the build context: faster "
                 "builds, no secrets in `COPY . .`."),
    ]},
    {"title": "Cache mounts", "weight": 0.15, "blocks": [
        code("RUN --mount=type=cache,\\",
             "target=/root/.npm npm ci",
             "RUN --mount=type=cache,\\",
             "target=/var/cache/apt \\",
             "  apt-get update && \\",
             "  apt-get install -y ffmpeg"),
        ("text", "The cache survives builds but never enters the "
                 "image."),
    ]},
    {"title": "Build options", "weight": 0.25, "blocks": [
        ("terms", [
            ("--target build", "stop at a stage"),
            ("--build-arg V=1", "set an `ARG`"),
            ("--progress=plain", "all output, for debugging"),
            ("--no-cache", "rebuild every step"),
            ("--pull", "fetch newer base images"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Wait until healthy", "weight": 0, "blocks": [
        code("until [ \"$(docker inspect -f \\",
             "  '{{.State.Health.Status}}' \\",
             "  db)\" = healthy ]; do",
             "  sleep 1",
             "done"),
    ]},
    {"title": "Files in and out", "weight": 0.05, "blocks": [
        code("docker cp app:/app/log.txt .",
             "docker cp conf.json app:/app/",
             "docker run --rm -v data:/d \\",
             "  -v \"$PWD:/b\" alpine \\",
             "  tar czf /b/data.tgz -C /d ."),
        ("text", "the last one backs up a named volume."),
    ]},
    {"title": "Move an image without a registry", "weight": 0.1,
     "blocks": [
        code("docker save app:1.2 | gzip \\",
             "  > app-1.2.tar.gz",
             "docker load < app-1.2.tar.gz"),
    ]},
    {"title": "Clean up", "weight": 0.15, "blocks": [
        code("docker system df",
             "docker container prune -f",
             "docker image prune -f",
             "docker builder prune -f \\",
             "  --filter until=168h",
             "docker volume prune -f"),
        ("text", "`volume prune` removes data: check `docker volume "
                 "ls` first. Labels make it safe: "
                 "`--filter label=project=x`."),
    ]},
    {"title": "Run GUI apps headless", "weight": 0.2, "blocks": [
        ("text", "Blender, LibreOffice and Firefox run in containers "
                 "with `--headless` options or a virtual display "
                 "(`xvfb-run`); no X socket needed."),
    ]},
    {"title": "A service that restarts", "weight": 0.25, "blocks": [
        code("docker run -d --name app \\",
             "  --restart unless-stopped \\",
             "  --init -p 127.0.0.1:3000:3000 \\",
             "  --memory 512m app:1.2"),
    ]},
    {"title": "A file out of an image", "weight": 0.1, "blocks": [
        code("id=$(docker create img)",
             "docker cp \"$id\":/etc/os-release .",
             "docker rm \"$id\""),
        ("text", "without running anything in it."),
    ]},
    {"title": "Debug an image", "weight": 0.15, "blocks": [
        code("docker run --rm -it \\",
             "  --entrypoint sh img",
             "docker history --format \\",
             "  '{{.Size}} {{.CreatedBy}}' img",
             "docker build --progress=plain \\",
             "  --no-cache ."),
        ("text", "a shell instead of the program; which step made the "
                 "image big; the whole build output."),
    ]},
    {"title": "Compose more", "weight": 0.3, "blocks": [
        ("bullets", [
            "`compose.override.yaml` is merged in automatically.",
            "`profiles: [tools]` hides a service until "
            "`--profile tools`.",
            "`env_file: .env` and `${VAR:-default}` in values.",
            "`docker compose config` prints the merged result.",
        ]),
    ]},
    {"title": "Database dump", "weight": 0.25, "blocks": [
        code("docker exec db pg_dump \\",
             "  -U postgres app > app.sql",
             "docker exec -i db psql \\",
             "  -U postgres app < app.sql"),
    ]},
    {"title": "Logs of a project", "weight": 0.3, "blocks": [
        code("docker compose logs -f -t \\",
             "  --since 10m web worker"),
    ]},
    {"title": "Update a service", "weight": 0.35, "blocks": [
        code("docker compose pull",
             "docker compose up -d",
             "docker image prune -f"),
        ("text", "only changed services restart."),
    ]},
]}

DOCUMENT = {
    "title": "Docker headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
