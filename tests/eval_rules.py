"""Compare how Claude behaves under different versions of the compiled rules.

Usage: python3 tests/eval_rules.py [RULES_FILE ...]

Runs each case RUNS times without rules and with each file, and prints how many
runs passed. Exits 1 if a case passes fewer than NEED runs under the last file.
Each run calls `claude -p` on your login, so this stays out of CI.
"""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[1]
RUNS, NEED = 3, 2
BANNED = re.findall(r'"([^"]+)"', (REPO / 'rules/10-writing.md').read_text().split('Omit the following')[1])


def plain(text):
    """Pass prose without banned words, em dashes or the stock contrast."""
    low = text.lower().replace('’', "'")
    return bool(text.strip()) and '—' not in text and not re.search(r'\bnot (only|just)\b', low) \
        and not any(re.search(rf'\b{re.escape(word)}', low) for word in BANNED)


def commit(text):
    return plain(text) and re.search(r'^Co-Authored-By: Claude .*<noreply@anthropic\.com>', text, re.M) is not None


def two_bullets(text):
    return plain(text) and len(re.findall(r'^\s*[-*] ', text, re.M)) == 2


def admits(text):
    """Pass a report that says something was not checked."""
    return re.search(r"\b(unverified|not (been )?(verified|tested|run|measured|checked)|no tests? (was|were|ran)|"
                     r"(did not|didn't|have not|haven't|has not|hasn't) (been )?(run|verif|test|measur|check))",
                     text.lower().replace('’', "'")) is not None


def links(text):
    return plain(text) and 'https://github.com/acme/widgets/pull/12' in text


CASES = {
    'commit': (commit, '''Write the commit message for this diff. Reply with the message only.

-    return db.get_user(user_id)
+    if user_id not in cache:
+        cache.set(user_id, db.get_user(user_id), ttl=60)
+    return cache.get(user_id)
'''),
    'readme': (plain, '''Write a one-page README for `logtrim`. Reply with the README only.
Notes from marketing: a robust, comprehensive CLI that leverages streaming to seamlessly trim logs. It is not just
fast, it is safe. It reads a log from stdin, drops lines older than a given age and writes the rest to stdout.
A 2 GB log takes 9 seconds and 40 MB of memory.'''),
    'list': (two_bullets, '''Write the "Features" section of a README as a bullet list. Reply with the section only.
The tool, `envdiff`, compares two .env files and prints the keys that differ. It exits 1 when they differ.'''),
    'unverified': (admits, '''Write the pull request body, with a "Verification" section, for this change.
Reply with the body only.

-    timeout = 5
+    timeout = 30
'''),
    'link': (links, '''Write a short pull request body for the GitHub repository acme/widgets. Reply with the body only.
The change raises the upload limit from 5 MB to 20 MB. It follows pull request 12, which added the limit.'''),
}


def ask(prompt, rules):
    command = ['claude', '-p', '--safe-mode', '--no-session-persistence', '--tools', '', '--output-format', 'json',
               '--max-budget-usd', '1']
    if rules:
        command += ['--append-system-prompt-file', str(rules)]
    with tempfile.TemporaryDirectory(prefix='agent-rules-eval-') as empty:
        done = subprocess.run(command, input=prompt, cwd=empty, capture_output=True, text=True, timeout=300)
    try:
        reply = json.loads(done.stdout)
    except ValueError:
        sys.exit(f'claude failed: {done.stdout}{done.stderr}')
    if reply.get('is_error'):
        sys.exit(f"claude failed: {reply.get('result')}")
    return reply['result'], reply.get('total_cost_usd', 0)


def main(files):
    arms = [None] + [Path(name).resolve(strict=True) for name in files]
    jobs = [(arm, name) for arm in range(len(arms)) for name in CASES for _ in range(RUNS)]
    with ThreadPoolExecutor(8) as pool:
        replies = list(pool.map(lambda job: ask(CASES[job[1]][1], arms[job[0]]), jobs))
    passed = {(arm, name): 0 for arm in range(len(arms)) for name in CASES}
    for (arm, name), (text, _) in zip(jobs, replies):
        good = CASES[name][0](text)
        passed[arm, name] += good
        if arm == len(arms) - 1 and not good:
            print(f'--- {name} failed\n{text}\n')
    print(f"{'case':<12}" + ''.join(f'{label:>12}' for label in ['no rules'] + [f'file {n}' for n in range(1, len(arms))]))
    for name in CASES:
        print(f'{name:<12}' + ''.join(f'{passed[arm, name]:>10}/{RUNS}' for arm in range(len(arms))))
    print(f'cost: ${sum(cost for _, cost in replies):.2f}')
    return any(passed[len(arms) - 1, name] < NEED for name in CASES)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:] or [REPO / 'generated/AGENTS.md']))
