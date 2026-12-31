---
title: "Linux+ XK0-006 Automation, Orchestration, and Scripting"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Practice Bash, text processing, and Python compatibility for Linux+ XK0-006. Review Git, containers, and infrastructure automation."
genre: ["CompTIA Linux+ Course", "Shell Scripting", "Containers", "Automation", "DevOps", "Docker", "Kubernetes", "Ansible", "Infrastructure as Code", "Linux Certification"]
tags: ["CompTIA Linux+", "XK0-006", "Bash scripting", "regular expressions", "grep", "sed", "awk", "JSON", "YAML", "Git", "Docker", "Podman", "Kubernetes", "Ansible", "Infrastructure as Code", "automation", "containers"]
cover: "/img/cover/comptia-linux-scripting-containers-automation-2.webp"
coverAlt: "A modern IT workspace featuring a laptop with code snippets in a terminal, surrounded by colorful icons of Docker, Git, and Ansible on a dark background."
coverCaption: "Practice automation and scripting for Linux+ XK0-006"
---

[Click Here to Return To the CompTIA Linux+ Course Page](/linux-plus-start/)

**Automation, Orchestration, and Scripting** is **17%** of the **CompTIA Linux+ XK0-006** exam. This lesson covers Bash, text processing, Git, and repeatable configuration. It also introduces containers, which the current exam places in Services and User Management. Use the [services lab](/linux-plus/services-user-management/) for container operations and the official objectives to track each domain separately.

## Bash Scripting

For a Bash script you run directly, start with a **shebang** naming the interpreter:

```bash
#!/usr/bin/env bash
set -euo pipefail
```

**Variables** hold values, and `$(...)` captures command output:

```bash
name="web01"
today=$(date +%F)
echo "Backing up $name on $today"
```

*Quote variables with double quotes so spaces and special characters do not break the command.*

**Conditionals** branch on test expressions. Common tests are `-f` (file exists), `-d` (directory), and `-z` (empty string):

```bash
if [ -f /etc/nginx/nginx.conf ]; then
  echo "config present"
elif [ -d /etc/nginx ]; then
  echo "directory but no config"
else
  echo "nginx not installed"
fi
```

**Read what the file test establishes.** `-f` checks for a regular file. A missing or inaccessible configuration path leaves the installation status open. Check the package inventory and configured path before deciding whether nginx is installed.

**Loops** repeat work:

```bash
for host in web01 web02 web03; do
  ping -c1 "$host" >/dev/null && echo "$host up"
done

count=0
while [ "$count" -lt 5 ]; do
  echo "attempt $count"
  count=$((count + 1))
done
```

**Functions** group reusable logic, and **$?** holds the exit code of the last command:

```bash
log() { echo "[$(date +%T)] $1"; }

backup() {
  tar -czf "/backups/$1-$(date +%F).tar.gz" "/srv/$1"
  return $?
}

backup web
if [ $? -eq 0 ]; then log "backup ok"; else log "backup failed"; fi
```

A complete worked script that checks a service and restarts it:

```bash
#!/usr/bin/env bash
set -euo pipefail
SERVICE="$1"

if ! systemctl is-active --quiet "$SERVICE"; then
  echo "$SERVICE is down, restarting"
  systemctl restart "$SERVICE"
else
  echo "$SERVICE is healthy"
fi
```

### Trace a failed check (4.2)

A service check receives a **retry limit** as its first argument. Decide whether the value is present, whether the text represents digits and whether the number lies inside the allowed range. Keep a separate failure outcome for each case.

| Decision | Bash operation |
|---|---|
| **Inspect input** | `$1` is the first argument. `${var}` marks a parameter boundary. `-n` tests a nonempty string, `-z` an empty one and `!` negates a test. |
| **Validate syntax** | In `[[ ... ]]`, `=~` matches a regular expression. Anchor both ends when the entire input must match. |
| **Compare numbers** | `-eq` and `-ne` test equality and inequality. `-lt` and `-le` test below and at most. `-gt` and `-ge` test above and at least. |
| **Compare strings** | Inside `[[ ... ]]`, `=` and `==` test equality with a quoted literal, `!=` tests inequality and `<` or `>` compares sort order. |
| **Choose a branch** | `case` selects a matching pattern. `until` repeats while its condition fails. Give a retry loop a finite limit. |

**Worked check.** Accept decimal digits from 1 through 5 with no leading zero. An empty value fails presence, `3x` fails syntax and `10` exceeds the limit. A string comparison would put `10` before `5` in the C locale. *Use numeric tests for inclusive bounds. Bash string tests inside `[[ ... ]]` do not accept `<=` or `>=` as comparison operators.*

**Trace the syntax test.** In Bash, **`[[ $value =~ ^[123456789][0123456789]*$ ]]`** requires a nonzero first digit followed by zero or more digits. The anchors require a match across the entire value. Both **`3`** and **`10`** pass syntax, while **`03`** fails. For this single-digit limit, reject values longer than one digit before arithmetic to avoid integer overflow on oversized inputs. Then check the upper bound.

**Distinguish a missing argument from an empty one.** Save this check as `check-input.sh`. Bash with `set -u` treats an absent `$1` as an error. Check the count before reading the value. Run `bash check-input.sh`, `bash check-input.sh ""` and `bash check-input.sh 3`. Expect `missing` and `empty` with status `2`, then `supplied: 3` with status `0`.

```bash
set -u
if (( $# == 0 )); then
  printf '%s\n' missing
  exit 2
fi
if [[ -z $1 ]]; then
  printf '%s\n' empty
  exit 2
fi
printf 'supplied: %s\n' "$1"
```

**Command substitution** uses **`$(...)`** or legacy backticks to capture output. A **subshell** in parentheses isolates changes to shell state. **`IFS`** controls field splitting in Bash. In awk, **`OFS`** separates fields printed with commas.

- **`local`** limits a variable to a function’s dynamic scope. **`export`** passes a variable to child processes.
- **`set`** adjusts shell options or positional arguments. **`unset`** removes a variable and **`unalias`** removes a shortcut.
- **Exit status** changes after each command. Test the backup call directly in a conditional when handling failure under **`set -e`**. Otherwise the shell risks exiting before your error message.

**Carry failures out of a function.** Bash suspends `set -e` for commands inside a function tested by `if`. Use an explicit failure check around each step that must pass. Run this harmless example in a fresh Bash process. Expect `rejected` and no `finished` line. The final status is `1`.

```bash
set -e
check_copy() {
  false || return 1
  printf '%s\n' finished
}
if check_copy; then
  printf '%s\n' accepted
else
  printf '%s\n' rejected
  exit 1
fi
```

The example represents a failed prerequisite with `false`. Without the explicit `return`, the later successful `printf` would become the function's result. [GNU Bash `set` reference](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)

## Environment and Shell Initialization

Login shells read **/etc/profile** and **~/.bash_profile**. Interactive non-login shells read **~/.bashrc**. Put exported variables and PATH changes where every shell sees them:

```bash
export PATH="$HOME/bin:$PATH"
export EDITOR=vim
alias ll='ls -lh'
```

**Find the profile Bash actually reads.** A login shell tries `~/.bash_profile`, `~/.bash_login` and `~/.profile` in order after `/etc/profile`. Bash reads the first readable personal file. An interactive non-login shell reads `~/.bashrc`; a login profile might explicitly source it. Before debugging a missing variable, record the shell mode and which file sets the value. [GNU Bash startup files](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html)

## Text Processing and Regular Expressions

**grep** searches with patterns, **sed** edits streams, and **awk** processes fields.

```bash
grep -E "error|fail" /var/log/syslog       # extended regex, two patterns
grep -ri "timeout" /etc/                    # recursive, case-insensitive
sed 's/old/new/g' config.txt                # replace all on each line
sed -i '/^#/d' config.txt                   # delete comment lines in place
awk '{print $1, $4}' access.log             # print fields 1 and 4
awk -F: '$3 >= 1000 {print $1}' /etc/passwd # regular user accounts
```

**Check the evidence behind the label.** The `awk` filter reports local `/etc/passwd` entries with UID values at least 1000. A service identity assigned UID 1500 meets the filter. Inspect the distribution's UID allocation settings and account purpose before counting interactive users. [Linux UID allocation defaults](https://man7.org/linux/man-pages/man5/login.defs.5.html)

**Distinguish no match from a failed search (1.5 and 4.2).** Run the following in a fresh Bash process. Read the status of each stage before another command changes it. GNU `grep` returns `0` for a match, `1` for no match and `2` for a search error. `wc` prints zero for the last two cases. With `pipefail`, the pipeline preserves the nonzero search status. In a script that enables `set -e`, test the pipeline in a conditional if your handler needs to inspect a nonzero result. [GNU grep exit status](https://www.gnu.org/software/grep/manual/html_node/Exit-Status.html)

```bash
set -o pipefail
for pattern in ok missing '['; do
  printf '%s\n' ok | grep -E "$pattern" | wc -l
  printf 'pipeline=%s stages=%s\n' "$?" "${PIPESTATUS[*]}"
done
```

Expect counts `1`, `0` and `0`, pipeline statuses `0`, `1` and `2`, and one diagnostic for the invalid expression.

A real example that counts requests per IP in a web log:

```bash
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head
```

## Structured Data: JSON and YAML

Parse **JSON** with **jq** and read **YAML** in playbooks and compose files:

```bash
curl -s https://api.example.com/status | jq '.services[] | .name'
jq '.version' package.json
```

## Version Control with Git

**Git** tracks changes and supports collaboration:

The original command block below preserves two branch-creation approaches and remote examples for comparison. Do not execute every line as one sequence. `git branch -M main` renames the current branch, so it conflicts with the later feature-branch flow. The push and pull commands contact a configured remote. For local practice, use a fresh repository and run this sequence instead:

```bash
git init -b main
touch README.md
git add README.md
git commit -m "initial commit"
git switch -c feature-x
# edit README.md, then stage and commit the change
git add README.md
git commit -m "add a reviewed feature"
git switch main
git merge feature-x
git log --oneline --graph --decorate -5
```

```bash
git init
git add .
git commit -m "initial commit"
git branch feature-x
git checkout feature-x
git branch -M main
git switch -c feature-x
# edit and commit a change on feature-x before merging
git add .
git commit -m "add a reviewed feature"
git switch main
git merge feature-x
git remote add origin git@github.com:team/repo.git
git push -u origin main
git pull
git log --oneline --graph --decorate -5
```

These commands use independent branches. The feature branch must contain a new commit before switching to `main` and merging it. This local example does not need a remote, push, or pull.

This sentence describes the corrected local sequence above. The preserved block below combines older alternatives and remote examples, so inspect it rather than running it as one script.

Use a **.gitignore** to keep secrets and build output out of the repository:

```
*.log
.env
node_modules/
```

### Inspect changes before merging (4.4)

**`git clone`** starts from an existing repository. Check the author identity in **`git config`** before committing. **`git diff`** compares working changes with the index and **`git diff --staged`** shows the next commit’s staged changes. A **tag** names a point in history.

**`git pull`** fetches and integrates upstream changes according to the selected strategy. **`git push`** proposes updates to remote references. Keep the exercise local while you review the staged changes.

**Check.** You staged an unrelated report alongside a script. A path-specific **`git reset`** against the current commit unstages the report while leaving the working file intact. Verify the staged diff contains only the intended script. *Ignore rules have no effect on files already tracked.* If a secret reached history, follow the incident process and rotate the credential.

## Containers

A **container** packages an application with its dependencies and shares the host kernel. Run them with **Docker** or the daemonless **Podman** (the commands match):

Choose one `docker run` command below. Both use the name `web` and host port 8080, so they are alternatives. The second keeps the published port on loopback for local practice.

```bash
docker run -d --name web -p 8080:80 nginx
docker run -d --name web -p 127.0.0.1:8080:80 nginx
docker ps
docker images
docker exec -it web /bin/sh
docker logs web
```

A **Dockerfile** builds a custom image. Each instruction is explained:

```dockerfile
FROM python:3.12-slim          # base image
WORKDIR /app                   # set the working directory
COPY requirements.txt .        # copy dependency list
RUN pip install -r requirements.txt   # install dependencies in a layer
COPY . .                       # copy the application code
EXPOSE 8000                    # document the listening port
CMD ["python", "app.py"]       # default command
```

The annotated Dockerfile above is a reading example. Inline comments after Dockerfile instructions can become instruction arguments. The runnable version below keeps comments separate:

```dockerfile
# base image
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["python", "app.py"]
```

Build this example only after adding `app.py` and `requirements.txt` to the same disposable directory. Keep Dockerfile comments on separate lines. A `#` after an instruction can become part of that instruction's arguments, so an annotated reading example is not automatically a valid build file. Use a standard-library HTTP server in `app.py` or install only reviewed dependencies. Bind the container port to `127.0.0.1` for local-only practice.

Minimal `app.py` fixture:

```python
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"local lab is running\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
```

Create an empty `requirements.txt` for this standard-library example. Build from the lab directory and verify `http://127.0.0.1:8080/` after binding the container's 8000 port to local host port 8080. `EXPOSE 8000` documents the container port; the Compose `ports` entry controls host publication.

**Docker Compose** runs multi-container apps from one file:

The original Compose fragment below is retained as a contrast example. It has conflicting host-port mappings and duplicate password keys. Do not run it. Use the corrected local-only example after it.

```yaml
services:
  web:
    build: .
    ports:
      - "8080:8000"
      - "127.0.0.1:8080:8000"
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: secret
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set a disposable value in an ignored .env file}
```

Add `.env` to `.gitignore` before setting the disposable database password. Do not commit credentials or publish the database port for this local exercise.

Use this corrected local-only Compose example with a distinct host port and one password source:

```yaml
services:
  web:
    build: .
    ports:
      - "127.0.0.1:8081:8000"
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?set a disposable value in an ignored .env file}
```

*Containers share the host kernel, so a kernel-level escape affects every container. Keep images minimal and patched.*

## Kubernetes Basics

**Kubernetes** orchestrates containers across machines. Learn the core objects:

- A **pod** is the smallest unit and holds one or more containers
- A **node** is a worker machine
- A **deployment** manages replica pods and rolling updates
- A **service** gives pods a stable network endpoint

```bash
kubectl get pods
kubectl get deployments
kubectl describe pod web-xyz
kubectl logs web-xyz
```

## Automation with Ansible

**Ansible** often configures systems over SSH without a target agent. A playbook describes tasks and desired state. Suitable modules and careful task design support idempotent runs, but not every module or playbook is idempotent. Run a second check and inspect the change report.

An inventory file:

```
[web]
web01.example.com
web02.example.com
```

A sample playbook that installs and starts nginx:

```yaml
- name: Configure web servers
  hosts: web
  become: true
  tasks:
    - name: Install nginx
      package:
        name: nginx
        state: present
    - name: Start and enable nginx
      service:
        name: nginx
        state: started
        enabled: true
```

Run it:

```bash
ansible-playbook -i inventory site.yml
```

**Infrastructure as Code (IaC)** applies the same idea to whole environments, so you version and rebuild infrastructure from text files.

### Follow a deployment (4.1)

A team needs to provision machines, configure packages and roll out an application. **Assign each change to one owner** so competing tools do not overwrite each other.

| Stage | Responsibility |
|---|---|
| **Provision** | OpenTofu providers call infrastructure APIs for declared resources. Protect state because resource attributes might include sensitive values. |
| **Install** | Kickstart automates supported Linux installations. Cloud-init handles instance initialization on prepared images. |
| **Configure with Ansible** | Facts describe hosts. Collections package modules and roles. An ad hoc command handles a one-time task outside a playbook. |
| **Configure with Puppet** | Modules organize classes declaring resources. Agents use certificates for trust and report facts for catalog compilation. Local apply supports an agentless workflow without a central server. |

**Delivery check.** A continuous integration pipeline tests each proposed change. Moving policy and security tests earlier is **shift-left testing**. DevSecOps includes security throughout delivery. In continuous deployment, passing changes move through an automated release process. **GitOps** reconciles live state with the reviewed desired state in Git. *Correct the source of a bad setting before reconciliation restores the fault.*

### Select a workload controller

- **Kubernetes** supplies ordinary settings through ConfigMaps and sensitive values through Secrets. Pods consume values through environment variables or mounted volumes. Restrict access to Secrets and verify encryption at rest.
- **Docker Swarm** schedules service tasks on nodes. Scaling a replicated service changes the desired task count. An overlay network connects tasks across hosts.
- **Docker or Podman Compose** uses a file to describe related services. Compare startup with **`up`**, service output with **`logs`** and teardown with **`down`**. Check the installed Compose provider and volume retention before cleanup.

**Check.** Three replicas need one updated nonsecret setting. In Kubernetes, change the ConfigMap through the managed deployment process. For values read from the environment, replace the pods through a controlled rollout and verify all three report the new value.

## Scheduling and Debugging

Combine scripts with **cron** or **systemd timers** for unattended runs. Debug scripts with these flags:

```bash
bash -x script.sh        # print each command as it runs
set -e                   # exit on the first error
set -u                   # error on undefined variables
set -o pipefail          # fail if any piped command fails
shellcheck script.sh     # static analysis that catches common bugs
```

*These shell options catch many errors, but Bash has `errexit` exceptions and scripts still need explicit checks, tests, and rollback. Test failure paths before using a script against important data.*

## Use AI Generated Automation Responsibly

AI tools can draft shell commands, Ansible tasks, regular expressions, and infrastructure definitions. Treat the result as untrusted code. Check every command against the target distribution, test it in a disposable environment, inspect privilege changes and file deletions, and compare the resulting state with the intended state. Do not paste credentials, customer records, private keys, or sensitive configuration into a public model. Follow organizational policy for model choice and data handling, and require human review before deployment.

For example, an AI-generated `rm`, partitioning, or firewall command needs a dry run or a safe fixture first. A syntactically valid playbook does not prove that the selected hosts, variables, or privilege scope are correct. Keep an approved copy of the input, reviewed change, test output, and rollback steps.

### Test an AI suggestion (4.5)

**Prompt exercise.** Ask for a regular expression accepting decimal retry counts from 1 through 5. Specify Bash, reject whitespace and leading zeros, and require a reason for each decision. Use fictional inputs only. Compare the proposal against `1`, `5`, `0`, `6`, `03` and `3x`. Only the first two should pass.

**Review evidence** depends on the request. Check generated documentation against real behavior, lint advice with a linter, optimization claims against repeatable measurements and compliance advice against the applicable control. A security reviewer should examine changes to permissions and data handling.

*Check who sees prompts, retained logs and training data for each approved model.* A local model still needs access controls. A private endpoint still needs a retention policy.

## Monitor Automated Services and Jobs

Monitoring answers whether the service is working for its users, not only whether a process is running. A **service-level indicator (SLI)** is a measured signal such as successful request rate, latency, or job completion. A **service-level objective (SLO)** sets the target for an SLI over a defined period. A **service-level agreement (SLA)** is an external or contractual commitment and may include remedies if the target is missed.

For an automated backup job, record its last successful completion time, duration, exit status, and a restore verification result. A timer being active or a backup command exiting zero does not prove that the archive is complete or restorable. Use a health check, actionable threshold, and alert destination, then review the logs for the failed command. Protect logs from secrets and keep enough context to diagnose the failure.

| Signal | Example check | What it does not prove |
|---|---|---|
| Job status | Latest exit code and run time | That the output contains all required data |
| Service health | Local or remote health endpoint | That every user path works |
| Latency and errors | Request duration and failure rate | That a business workflow completed |
| Restore evidence | Test restore to an isolated destination | That untested restore paths work |

This gives practice for the Linux+ automation and monitoring topics. Use the [XK0-006 objective checklist](/linux-plus-start/) to identify further tools and scenarios that need a separate study note.

## Separate a script environment from configuration automation (4.1 and 4.3)

For a Python project, create a virtual environment, install only pinned project dependencies, and record the interpreter and package versions. Use a typed list for an ordered set of hosts and a dictionary for keyed attributes such as hostname and expected state. Keep indentation consistent because Python uses indentation to define blocks.

Use an explicit failure path and nonzero exit code when a required check fails. For example, if a backup file is absent, print a concise error to standard error and exit with status 1 instead of reporting success. Test both a valid fixture and a missing-file fixture, and verify the exit code as well as output.

Distinguish automation tools by state and scope. Puppet converges system configuration toward a declared state. OpenTofu manages infrastructure through provider operations and state that tracks managed resources. Cloud-init initializes a provisioned instance during its early lifecycle. A Python virtual environment isolates language dependencies. These tools solve different layers and do not replace one another.

For Git work, `fetch` downloads remote references without merging them into the current branch. `rebase` replays commits onto a new base and changes commit identities. `stash` temporarily stores uncommitted changes. `squash` combines multiple changes into one commit or review unit. Inspect the worktree and branch before choosing an operation, and avoid rebase on shared history unless the team agrees.

### Interpret a Python report (4.3)

A backup report lists two attempts. Each attempt uses a **dictionary** with a filename string, an integer byte count, a floating-point duration and a Boolean restore result. Keep the attempts in a **list** to preserve order.

**Built-in modules** such as **`sys`** ship inside the interpreter. Use **`sys`** for access to command arguments and a standard library module such as **`json`** for report serialization. Add external packages to the project’s virtual environment only when needed.

**Check.** A report contains the string `"false"` instead of the Boolean `False`. A nonempty string evaluates as true in a simple truth test. Reject a wrongly typed field before counting successes. *Verify the supported Python 3 version, use four spaces per indentation level under PEP 8 and test invalid input alongside the successful report.*

### Verify the target Python interpreter (4.3)

A dry-run job needs to distinguish an accepted restore plan from a plan awaiting review. Its script uses `match`, which Python introduced in 3.10. A scheduled job and an interactive shell might resolve different Python executables. Test the interpreter the job will run. [Python 3.10 language changes](https://docs.python.org/3/whatsnew/3.10.html#structural-pattern-matching)

Save this file as `report_state.py` in a disposable lab folder. The script reads a supplied status and changes no system state.

```python
import sys


def main():
    if len(sys.argv) != 2:
        print("Supply one status: ready or review", file=sys.stderr)
        return 2

    match sys.argv[1]:
        case "ready":
            print("READY: plan accepted")
            return 0
        case "review":
            print("HOLD: plan needs review", file=sys.stderr)
            return 1
        case _:
            print("ERROR: unknown status", file=sys.stderr)
            return 2


if __name__ == "__main__":
    sys.exit(main())
```

In the lab folder, use a Bash session and run each check:

```bash
command -v python3
python3 --version
python3 report_state.py ready
printf 'exit=%s\n' "$?"
python3 report_state.py review
printf 'exit=%s\n' "$?"
python3 report_state.py unexpected
printf 'exit=%s\n' "$?"
```

| Input on Python 3.10 or later | Expected output | Exit code |
|---|---|---|
| `ready` | `READY: plan accepted` | `0` |
| `review` | `HOLD: plan needs review` | `1` |
| `unexpected` | `ERROR: unknown status` | `2` |

If your lab already has a Python 3.9 interpreter, run the same file with its explicit path. Expect a `SyntaxError` before any of the three application messages. This is an interpreter compatibility failure. A `HOLD` on a compatible interpreter is a review result. Record the path and version alongside the output so the next operator knows which failure occurred.

Check maintenance status before choosing a runtime for deployment. Python 3.10 meets the script's syntax requirement and reached upstream end of life in October 2026. A Linux distribution might maintain its own package on a different schedule. Record the release series and check the support dates for the package you plan to run. [Python release status](https://devguide.python.org/versions/)

A virtual environment inherits the interpreter used to create it. If the scheduled job points to Python 3.9, select an approved supported interpreter or revise and retest the script for the required runtime. Re-run all three inputs with the executable specified in the job. Keep the system's Python selection in place.

## Review a Deployment and Its Inputs (4.1 to 4.5)

| Request | Review the decision |
|---|---|
| Provision a new host while no operator is present | Use an approved unattended deployment profile. Compare agent-based operation with controller access through an authorized interface. Boot and enroll one disposable host, verify the identity and network, then record what must pass before expanding the rollout. |
| Run a deployment service and a database together | A Compose file declares the services, their network and persistent volumes. The up operation starts the defined application. The down operation stops and removes the project containers and networks according to its options. Record which volumes must survive and verify before cleanup. |
| Reject an invalid file argument in a shell script | Check whether the argument is empty, whether the target is a directory or a regular file, and whether it sits inside the approved lab path. Observe the exit status immediately after the operation under review. A shell interpreter directive selects the interpreter when the script is launched directly. |
| Hand a Python check to another operator | Record the supported interpreter, dependency versions and how to select the isolated environment. Verify positive and negative inputs. A package groups reusable modules. Verify the approved dependency source before installing it in the target environment. |
| Approve AI-generated automation | Check the proposed configuration against the service requirements and least-privilege policy. Compare the before and after state in a disposable environment. Run linting, tests and a human review before deployment. Review the model's training or data retention terms under organizational policy before sharing source or logs. |

Record a proposed change, tested input, actual exit status, approved version and cleanup before you call the workflow ready. Keep a scheduled restart out of the acceptance criteria unless the test demonstrates a real need for one.

## Next Steps

Automation pairs with the hardening from [Linux Security](/linux-plus/linux-security/) and the administration in [Linux System Management](/linux-plus/linux-system-management/). When automation breaks, [Linux Troubleshooting](/linux-plus/linux-troubleshooting/) helps you find the root cause.

Return to the [CompTIA Linux+ Course](/linux-plus-start/) and measure your readiness with the [CompTIA Linux+ Practice Test](/linux-plus-practice-test/).
