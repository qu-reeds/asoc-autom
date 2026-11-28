#!/usr/bin/env python3
"""Concurrency tests for tools/swarm.py.   SWARM_REPO=/path/to/the/repository python3 test_swarm.py

Each test builds its own bare remote and clones in a temporary directory; the repository under test
is only cloned from. Tests marked expectedFailure encode behaviour that is broken at decd5ae (the
comment says how): once fixed they report "unexpected success", the cue to delete the decorator.
Standard library only; about a minute (one test waits out six refused pushes).
"""
import os, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

REPO = os.environ.get("SWARM_REPO") or str(Path(__file__).resolve().parent.parent)
ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
SKEW = ("import sys,datetime as d,importlib.util as u\nh=float(sys.argv.pop(1))\n"   # swarm.py on a wrong clock
        "s=u.spec_from_file_location('swarm','tools/swarm.py');m=u.module_from_spec(s);s.loader.exec_module(m)\n"
        "r=m.now;m.now=lambda:r()+d.timedelta(hours=h);sys.exit(m.main())")
FLAKY = ('#!/bin/sh\n# the first push really lands, then reports failure, as a dropped connection would\n'
         'case " $* " in *" push "*) [ -e "$MARK" ] || { "$REAL" "$@"; : > "$MARK"; exit 1; };; esac\nexec "$REAL" "$@"\n')
HEAD = "### 2026-11-28 | claude-code | pass"
QUOTE = "".join(f"> line {i} of a passage that both marks quote exactly\n" for i in range(1, 5))
LIMIT = r"^max_live_holds:.*$"


def run(cwd, *args, env=None):
    p = subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True, text=True, env=env or ENV)
    return p.returncode, (p.stdout + p.stderr).strip()


def git(cwd, *args):
    rc, out = run(cwd, "git", *args)
    assert rc == 0, (args, out)
    return out


class SwarmCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="swarm-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.br = git(REPO, "rev-parse", "--abbrev-ref", "HEAD")
        git(self.tmp, "clone", "-q", "--bare", REPO, "remote.git")
        self.remote, self.n = self.tmp / "remote.git", 0
        seed = self.clone()               # start every test from an idle, open medium, whatever REPO holds today
        for hold in [h for h in (seed / "holds").iterdir() if h.name != "README.md"]:
            git(seed, "rm", "-q", "--", f"holds/{hold.name}")
        for key, value in (("max_live_holds", 6), ("hold_hours", 3), ("max_per_day", 99999)):
            self.sub(seed, "limits.conf", rf"^{key}:.*$", f"{key}: {value}", commit=False)
        self.sub(seed, "limits.conf", r"^quiet_at:.*\n", "", commit=False)
        git(seed, "commit", "-q", "--allow-empty", "-am", "test: an idle, open medium")
        git(seed, "push", "-q", "origin", f"HEAD:{self.br}")
        self.a, self.b = self.clone(), self.clone()
        self.ids = [p.stem for p in sorted((seed / "lines").glob("*.md")) if p.name != "README.md"
                    and re.search(r"^needs_owner:\s*$", p.read_text(), re.M) and "status: closed" not in p.read_text()]
        self.L, self.hold, self.line = self.ids[0], f"holds/{self.ids[0]}", f"lines/{self.ids[0]}.md"

    def clone(self):
        self.n += 1
        git(self.tmp, "clone", "-q", "-b", self.br, self.remote, f"c{self.n}")
        self.sw(self.tmp / f"c{self.n}", "identity")
        return self.tmp / f"c{self.n}"

    def sw(self, clone, *args, skew=0, env=None):
        head = [sys.executable, "-c", SKEW, skew] if skew else [sys.executable, "tools/swarm.py"]
        return run(clone, *head, *args, env=env)

    def claim(self, clone, line, *extra, by="claude-code", **kw):
        rc, out = self.sw(clone, "claim", line, "--by", by, *extra, **kw)
        m = re.search(r"session (\w+)", out)
        return rc, out, m.group(1) if m else ""

    def winners(self, clones, lines):
        ps = [subprocess.Popen([sys.executable, "tools/swarm.py", "claim", ln, "--by", f"k{i}"], cwd=c, env=ENV,
                               text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
              for i, (c, ln) in enumerate(zip(clones, lines))]
        return sum("\nacquired" in "\n" + p.communicate()[0] for p in ps)

    def medium(self, path):
        rc, out = run(self.remote, "git", "show", f"{self.br}:{path}")
        return out if rc == 0 else None

    def commit(self, clone, path, text, mode="a", msg="work", push=False):
        with open(clone / path, mode, encoding="utf-8") as f:
            f.write(text)
        git(clone, "add", "--", path)
        git(clone, "commit", "-q", "-m", msg, "--", path)
        if push:
            git(clone, "push", "-q", "origin", f"HEAD:{self.br}")

    def sub(self, clone, path, pattern, new, commit=True, push=False):
        text = re.sub(pattern, new, (clone / path).read_text(), count=1, flags=re.M)
        if commit:
            self.commit(clone, path, text, "w", f"edit {path}", push)
        else:
            (clone / path).write_text(text)

    def lapse(self, clone, line):
        self.sub(clone, f"holds/{line}", r"^until: .*$", "until: 2020-01-01T00:00Z", push=True)

    def failing_hook(self, path):
        path.write_text("#!/bin/sh\nexit 1\n")
        path.chmod(0o755)

    def state(self, clone):
        return git(clone, "rev-parse", "HEAD"), git(clone, "status", "--porcelain")

    def two_writers(self, a_text, b_text):
        self.commit(self.a, self.line, a_text)
        self.commit(self.b, self.line, b_text)
        self.sw(self.a, "sync")
        return self.sw(self.b, "sync")[0], self.medium(self.line)   # a stopped second writer is a fine outcome

    # ------------------------------------------------ what holds at decd5ae

    def test_parallel_claims_and_takeovers_of_one_line_have_one_winner(self):
        clones = [self.a, self.b] + [self.clone() for _ in range(4)]
        for line in self.ids[:3]:
            self.assertEqual(self.winners(clones, [line] * 6), 1)
        self.lapse(next(c for c in clones if (c / self.hold).exists()), self.L)
        self.assertEqual(self.winners(clones, [self.L] * 6), 1)      # six takeovers of one lapsed hold
        self.assertEqual([self.state(c)[1] for c in clones], [""] * 6)

    def test_max_live_holds_1_then_0_then_unreadable(self):
        c = self.clone()
        self.sub(self.a, "limits.conf", LIMIT, "max_live_holds: 1", push=True)
        self.assertEqual(self.winners((self.a, self.b, c), self.ids), 1)
        for stop in ("max_live_holds: 0", "max_live_holds: zero"):
            self.sub(self.a, "limits.conf", LIMIT, stop)
            self.assertEqual(self.sw(self.a, "sync")[0], 0)
            self.assertIn("not acquired", self.claim(self.b, self.ids[3])[1])
            self.assertIn("STOP", self.sw(c, "sync")[1])

    def test_claim_in_a_dirty_tree_commits_only_the_hold(self):
        for path in ("README.md", "AGENTS.md"):
            (self.a / path).write_text((self.a / path).read_text() + "\nlocal\n")
        (self.a / "untracked.txt").write_text("u\n")
        git(self.a, "add", "README.md")
        before = self.state(self.a)[1]
        self.assertEqual(self.claim(self.a, self.L)[0], 0)
        self.assertEqual(git(self.a, "show", "--name-only", "--format=", "HEAD"), self.hold)
        self.assertEqual(self.state(self.a)[1], before)

    def test_refused_push_or_unreachable_origin_grants_nothing_and_leaves_no_trace(self):   # slow
        self.failing_hook(self.remote / "hooks" / "pre-receive")
        self.commit(self.a, "README.md", "\nunpushed\n")
        (self.a / "AGENTS.md").write_text("staged\n")
        git(self.a, "add", "AGENTS.md")
        before = self.state(self.a)
        self.assertEqual(self.claim(self.a, self.L)[0], 1)
        git(self.a, "remote", "set-url", "origin", self.tmp / "nowhere.git")
        self.assertIn("not acquired", self.claim(self.a, self.L)[1])
        self.assertEqual(self.state(self.a), before)
        self.assertFalse((self.a / self.hold).exists())

    def test_only_the_holder_ends_a_hold_and_a_takeover_is_announced(self):
        _, _, sa = self.claim(self.a, self.L)
        self.sw(self.b, "release", self.L)                           # not B's to release
        self.assertIn(f"session: {sa}", self.medium(self.hold))
        self.lapse(self.a, self.L)
        rc, out, sb = self.claim(self.b, self.L, by="codex")
        self.assertTrue(rc == 0 and "lapsed hold" in out, out)
        self.assertEqual(self.sw(self.a, "renew", self.L, "--session", sa)[0], 1)
        self.sw(self.a, "release", self.L)
        self.assertIn(f"session: {sb}", self.medium(self.hold))
        self.assertRegex(self.sw(self.a, "sync")[1], "taken over")

    def test_conflict_in_a_non_union_file_changes_nothing(self):
        self.sub(self.b, "limits.conf", r"\A.*$", "# B's edit")
        self.assertEqual(self.sw(self.b, "sync")[0], 0)
        self.sub(self.a, "limits.conf", r"\A.*$", "# A's edit")
        before = self.state(self.a)
        rc, out = self.sw(self.a, "sync")
        self.assertTrue(rc == 2 and "limits.conf" in out, out)
        self.assertEqual(self.state(self.a), before)
        self.assertFalse(any((self.a / ".git" / d).exists() for d in ("MERGE_HEAD", "rebase-merge", "rebase-apply")))

    def test_claim_applies_the_gate_that_sync_applies(self):
        self.commit(self.a, "README.md", "\nx\n", msg="note\n\nCo-Authored-By: Some Model <m@example.com>")
        self.assertNotEqual(self.sw(self.a, "sync")[0], 0)
        self.claim(self.a, self.L)
        self.assertNotIn("Co-Authored-By", git(self.remote, "log", "--format=%B", self.br))

    def test_a_hand_written_hold_with_seconds_stands_and_a_stale_status_says_so(self):
        self.commit(self.a, self.hold, "by: human\nsession: h1\nsince: 2026-11-28T14:00Z\nuntil: 2099-01-01T00:00:00Z\n",
                    "w", push=True)
        self.assertIn("not acquired", self.claim(self.b, self.L)[1])
        self.assertEqual(self.claim(self.b, self.ids[1])[0], 0)
        self.assertIn("behind", self.sw(self.a, "status", "--stdout")[1])
        self.assertNotIn("someone removed it", self.sw(self.b, "release", self.ids[1])[1])   # was a false alarm at 767644e

    # ------------------------------------------------ broken at decd5ae

    # fixed 28 November: integrate() refuses when uncommitted edits overlap the medium's changes
    def test_a_stop_is_not_lost_in_conflict_markers(self):
        self.sub(self.b, "limits.conf", LIMIT, "max_live_holds: 0", push=True)       # the stop lands
        self.commit(self.a, "README.md", "\nunpushed\n")
        self.sub(self.a, "limits.conf", LIMIT, "max_live_holds: 4", commit=False)    # A was lowering it too
        self.sw(self.a, "sync")
        self.assertNotIn("<<<<<<<", (self.a / "limits.conf").read_text())
        self.assertEqual(git(self.a, "stash", "list"), "")
        self.assertIn("not acquired", self.claim(self.a, self.L)[1])

    @unittest.expectedFailure  # merge=union collapses two identical headings into one mark
    def test_two_marks_under_the_same_heading_stay_two(self):
        rc, text = self.two_writers(f"\n{HEAD}\n\nA wrote this.\n", f"\n{HEAD}\n\nB wrote this.\n")
        self.assertTrue(rc != 0 or text.count(HEAD) == 2, text[-300:])

    @unittest.expectedFailure  # merge=union splices two marks that quote the same four lines: A's ending lands under B's heading
    def test_two_marks_quoting_the_same_passage_are_not_spliced(self):
        rc, text = self.two_writers(f"\n### 2026-11-28 | k | pass\n\nA opens.\n\n{QUOTE}\nA concludes.\n",
                                    f"\n### 2026-11-28 | k | reading\n\nB opens.\n\n{QUOTE}\nB concludes.\n")
        self.assertTrue(rc != 0 or text.index("A concludes.") < text.index("| reading"), text[-500:])

    @unittest.expectedFailure  # claim's commit-failure path leaves holds/<id> behind; the clone then reads it as a live hold
    def test_failed_hold_commit_leaves_no_phantom_hold(self):
        self.failing_hook(self.a / ".git" / "hooks" / "pre-commit")
        self.assertEqual(self.claim(self.a, self.L)[0], 1)
        self.assertFalse((self.a / self.hold).exists())

    @unittest.expectedFailure  # renew ignores a failed commit and exits 0 with the medium unchanged
    def test_renew_that_did_not_reach_the_medium_does_not_exit_0(self):
        _, _, s = self.claim(self.a, self.L)
        self.failing_hook(self.a / ".git" / "hooks" / "pre-commit")
        before = self.medium(self.hold)
        rc, out = self.sw(self.a, "renew", self.L, "--session", s, "--hours", "2")
        self.assertEqual(self.medium(self.hold), before)
        self.assertNotEqual(rc, 0, out)

    @unittest.expectedFailure  # the renew commit stays local, then collides with the takeover on every later command
    def test_renew_that_loses_to_a_takeover_leaves_the_clone_usable(self):
        _, _, s = self.claim(self.a, self.L)
        self.lapse(self.a, self.L)
        url = git(self.a, "remote", "get-url", "origin")
        git(self.a, "remote", "set-url", "origin", self.tmp / "nowhere.git")   # A's network drops
        self.sw(self.a, "renew", self.L, "--session", s, "--hours", "2")
        self.assertEqual(self.claim(self.b, self.L)[0], 0)                      # B takes over meanwhile
        git(self.a, "remote", "set-url", "origin", url)
        self.assertEqual(self.sw(self.a, "sync")[0], 0)
        self.assertEqual(self.claim(self.a, self.ids[1])[0], 0)

    @unittest.expectedFailure  # a push that landed but reported failure: "not acquired: held by <itself>", for hold_hours
    def test_a_push_that_landed_after_all_is_recognised_as_the_hold(self):
        shim = self.tmp / "bin" / "git"
        shim.parent.mkdir()
        shim.write_text(FLAKY)
        shim.chmod(0o755)
        env = dict(ENV, PATH=f"{shim.parent}{os.pathsep}{ENV['PATH']}", REAL=shutil.which("git"), MARK=str(self.tmp / "mark"))
        rc, out, _ = self.claim(self.a, self.L, env=env)
        self.assertTrue(rc == 0 or self.medium(self.hold) is None, out)

    # fixed 28 November: claim and renew refuse a lifetime outside 0.1..hold_hours (tools/swarm.py, lifetime). Was: --hours -1 (or hold_hours: 0) prints "acquired" for a hold that is already lapsed
    def test_a_hold_born_lapsed_is_not_acquired(self):
        rc, out, _ = self.claim(self.a, self.L, "--hours", "-1")
        rc2, out2, _ = self.claim(self.b, self.L)
        self.assertFalse(rc == 0 and rc2 == 0, (out, out2))

    # fixed before 28 November 17:30Z: fetch names its refspec (tools/swarm.py, fetch). Was: fetch relies on the clone's refspec: origin/<medium> never moves and every push is refused
    def test_a_clone_with_a_narrow_refspec_still_follows_the_medium(self):
        git(self.a, "config", "remote.origin.fetch", "+refs/heads/elsewhere:refs/remotes/origin/elsewhere")
        self.assertEqual(self.claim(self.b, self.L)[0], 0)
        rc, out, _ = self.claim(self.a, self.ids[1])
        self.assertEqual(rc, 0, out)

    @unittest.expectedFailure  # liveness is each reader's own clock, and nothing senses a wrong one
    def test_a_wrong_clock_cannot_make_two_holders_unnoticed(self):
        self.assertEqual(self.claim(self.a, self.L)[0], 0)
        self.claim(self.b, self.L, by="codex", skew=4)                # fast clock: takes over a minute-old hold
        self.assertIn("clock", self.sw(self.a, "brief")[1])
        rc, out, _ = self.claim(self.a, self.ids[1], skew=-4)         # slow clock: a hold dead on arrival
        self.assertFalse(rc == 0 and self.claim(self.b, self.ids[1])[0] == 0, out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
