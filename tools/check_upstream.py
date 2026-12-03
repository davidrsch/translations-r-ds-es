#!/usr/bin/env python3
"""Report upstream book-source changes in the translation hub."""

import argparse
import hashlib
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / ".github" / "upstream-repositories.json"
STATE_PATH = ROOT / ".github" / "upstream-state.json"
API_ROOT = "https://api.github.com"


def api_request(path, method="GET", payload=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "translations-r-upstream-monitor",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = None if payload is None else json.dumps(payload).encode("utf-8")
    if data is not None:
        headers["Content-Type"] = "application/json"

    request = Request(f"{API_ROOT}{path}", data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=30) as response:
            response_body = response.read()
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"GitHub API request failed ({error.code}) for {path}: {details}"
        ) from error
    except URLError as error:
        raise RuntimeError(f"GitHub API request failed for {path}: {error}") from error

    if not response_body:
        return None
    return json.loads(response_body)


def is_source_file(filename, extensions):
    normalized_extensions = {extension.lower() for extension in extensions}
    return Path(filename).suffix.lower() in normalized_extensions


def diff_source_trees(previous_tree, current_tree):
    changes = []
    for filename in sorted(previous_tree.keys() | current_tree.keys()):
        previous_sha = previous_tree.get(filename)
        current_sha = current_tree.get(filename)
        if previous_sha == current_sha:
            continue
        if previous_sha is None:
            status = "added"
        elif current_sha is None:
            status = "removed"
        else:
            status = "modified"
        changes.append({"filename": filename, "status": status})
    return changes


def get_source_tree(repository, tree_sha, extensions):
    encoded_repository = quote(repository, safe="/")
    tree = api_request(
        f"/repos/{encoded_repository}/git/trees/{tree_sha}?recursive=1"
    )
    if tree["truncated"]:
        raise RuntimeError(
            f"The upstream Git tree for {repository} was truncated; "
            "the checkpoint was not advanced."
        )
    return {
        entry["path"]: entry["sha"]
        for entry in tree["tree"]
        if entry["type"] == "blob"
        and is_source_file(entry["path"], extensions)
    }


def build_issue_body(month, reports):
    lines = [
        f"El monitor detectó cambios en archivos fuente upstream durante {month}.",
        "",
        "Este informe no sincroniza forks ni modifica los repositorios traducidos. "
        "Revisa los cambios y decide manualmente si requieren actualizar una traducción.",
    ]

    for report in reports:
        lines.extend(
            [
                "",
                f"## [{report['translation']}](https://github.com/davidrsch/{report['translation']})",
                "",
                f"Fuente: [{report['repository']}](https://github.com/{report['repository']})",
                f"Comparación: [ver cambios]({report['compare_url']})",
            ]
        )
        files = report["files"]
        if files:
            lines.extend(["", "Archivos fuente modificados:"])
            for changed_file in files[:50]:
                filename = changed_file["filename"].replace("`", "\\`")
                lines.append(f"- `{filename}` ({changed_file['status']})")
            if len(files) > 50:
                lines.append(
                    "- Se muestran los primeros 50 archivos; consulta el enlace de "
                    "comparación para revisar la lista completa."
                )

    return "\n".join(lines) + "\n"


def build_issue_title(month, reports):
    batches = sorted(
        f"{report['repository']}:{report['previous_sha']}:{report['latest_sha']}"
        for report in reports
    )
    signature = hashlib.sha256("\n".join(batches).encode("utf-8")).hexdigest()[:10]
    return f"Cambios upstream para revisar - {month} ({signature})"


def upsert_issue(title, body):
    repository = os.environ.get("GITHUB_REPOSITORY")
    if not repository:
        raise RuntimeError("GITHUB_REPOSITORY is required to publish an upstream report.")
    if not os.environ.get("GITHUB_TOKEN"):
        raise RuntimeError("GITHUB_TOKEN is required to publish an upstream report.")

    issues_path = f"/repos/{repository}/issues?state=all&per_page=100"
    issues = api_request(issues_path)
    existing = next(
        (
            issue
            for issue in issues
            if "pull_request" not in issue and issue["title"] == title
        ),
        None,
    )
    if existing:
        if existing["state"] == "closed":
            print(f"Upstream report already closed: {existing['html_url']}")
            return
        issue = api_request(
            f"/repos/{repository}/issues/{existing['number']}",
            method="PATCH",
            payload={"body": body},
        )
        print(f"Updated upstream report: {issue['html_url']}")
        return

    issue = api_request(
        f"/repos/{repository}/issues",
        method="POST",
        payload={"title": title, "body": body},
    )
    print(f"Created upstream report: {issue['html_url']}")


def write_state(state):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=STATE_PATH.parent,
        delete=False,
    ) as temporary_file:
        json.dump(state, temporary_file, indent=2, sort_keys=True)
        temporary_file.write("\n")
        temporary_path = Path(temporary_file.name)
    temporary_path.replace(STATE_PATH)


def run(dry_run=False):
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    extensions = config["source_extensions"]
    sources = config["sources"]
    current_state = dict(state)
    reports = []

    for source in sources:
        repository = source["repository"]
        encoded_repository = quote(repository, safe="/")
        branch = quote(source["branch"], safe="")
        latest_commit = api_request(
            f"/repos/{encoded_repository}/commits/{branch}"
        )
        latest_sha = latest_commit["sha"]
        previous_sha = state.get(repository)

        if previous_sha is None:
            current_state[repository] = latest_sha
            print(f"Initialized checkpoint for {repository} at {latest_sha}.")
            continue
        if previous_sha == latest_sha:
            print(f"No upstream change for {repository}.")
            continue

        previous_commit = api_request(
            f"/repos/{encoded_repository}/git/commits/{previous_sha}"
        )
        previous_tree = get_source_tree(
            repository, previous_commit["tree"]["sha"], extensions
        )
        current_tree = get_source_tree(
            repository, latest_commit["commit"]["tree"]["sha"], extensions
        )
        changed_files = diff_source_trees(previous_tree, current_tree)
        current_state[repository] = latest_sha

        if changed_files:
            reports.append(
                {
                    "translation": source["translation"],
                    "repository": repository,
                    "files": changed_files,
                    "previous_sha": previous_sha,
                    "latest_sha": latest_sha,
                    "compare_url": (
                        f"https://github.com/{repository}/compare/"
                        f"{previous_sha}...{latest_sha}"
                    ),
                }
            )
            print(
                f"Found {len(changed_files)} source-file changes for "
                f"{repository}."
            )
        else:
            print(f"No book-source changes for {repository}.")

    if reports:
        month = datetime.now(timezone.utc).strftime("%Y-%m")
        title = build_issue_title(month, reports)
        body = build_issue_body(month, reports)
        if dry_run:
            print(f"\nDry run: would create or update '{title}'.\n\n{body}")
        else:
            upsert_issue(title, body)

    if current_state != state:
        if dry_run:
            print("\nDry run: upstream checkpoints would be updated.")
        else:
            write_state(current_state)
            print("Updated upstream checkpoints.")
    elif not reports:
        print("No upstream source changes to report.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Check public upstreams without creating issues or changing state.",
    )
    args = parser.parse_args()
    try:
        run(dry_run=args.dry_run)
    except (KeyError, json.JSONDecodeError, OSError, RuntimeError) as error:
        print(f"Upstream check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
