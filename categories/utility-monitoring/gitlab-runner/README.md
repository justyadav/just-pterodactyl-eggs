# GitLab Runner Egg

Pterodactyl Panel egg for running GitLab CI/CD Runner (`gitlab/gitlab-runner:latest`).

## Original Project
Created by: **YADUVANSHI1816_**
Repository: [just-pterodactyl-eggs](https://github.com/justyadav/just-pterodactyl-eggs)

## Egg Contributor
Website: [enderbot.bond](https://enderbot.bond)
Instagram: [yadauvanshi1816_](https://instagram.com/yadauvanshi1816_)
Discord: `yadauvanshi1816_`

## Features
- Executes GitLab CI/CD jobs
- Multiple executors: Docker, Shell, Kubernetes, VirtualBox, SSH, etc.
- Auto-registration on startup
- Supports GitLab.com and self-hosted GitLab
- Concurrent job execution
- Docker-in-Docker support (via docker.sock mount)

## Usage
1. Import `egg.json` into Pterodactyl Panel.
2. Get registration token from GitLab: Admin Area > Overview > Runners > "Register an instance runner".
3. Configure `REGISTRATION_TOKEN` and `REGISTER_URL` (your GitLab instance URL).
4. Set `RUNNER_NAME`, `RUNNER_EXECUTOR` (default: docker), `RUNNER_TAGS`, `RUNNER_LIMIT`.
5. For Docker executor: configure `DOCKER_IMAGE`, `DOCKER_PRIVILEGED`, `DOCKER_PULL_POLICY`.
6. **Mount `/var/run/docker.sock`** from host for Docker executor to work.
7. Start runner - it will auto-register on first run.
8. Verify in GitLab: Admin > Runners.

## Environment Variables
| Variable | Description | Default |
|----------|-------------|---------|
| REGISTRATION_TOKEN | Runner registration token | (required) |
| REGISTER_URL | GitLab instance URL | https://gitlab.com/ |
| RUNNER_NAME | Runner name | pterodactyl-runner |
| RUNNER_EXECUTOR | Executor type | docker |
| RUNNER_TAGS | Runner tags (comma-separated) | pterodactyl,docker |
| RUNNER_LIMIT | Max concurrent jobs | 1 |
| DOCKER_IMAGE | Default Docker image | alpine:latest |
| DOCKER_PRIVILEGED | Privileged mode | false |
| DOCKER_PULL_POLICY | Pull policy | if-not-present |

## Ports
| Port | Protocol | Description |
|------|----------|-------------|
| (none) | - | No exposed ports needed |

## Notes
- Config persists in `/etc/gitlab-runner` mount.
- Working directory in `/home/gitlab-runner` mount.
- **Docker executor requires `/var/run/docker.sock` mount** from host.
- For Docker-in-Docker (DinD), use `DOCKER_PRIVILEGED=true` and consider separate DinD service.
- Runner auto-registers on first run if config.toml doesn't exist.
- Use tags to route specific jobs to this runner.
- Supports ARM64 and AMD64 architectures.
- For Kubernetes executor, additional config needed (kubeconfig, namespace, etc.).