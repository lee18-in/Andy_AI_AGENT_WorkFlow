#!/usr/bin/env python3
"""Skills 回歸測試；全部寫入 temp fixture，禁止碰實際安裝與 remote。"""
import argparse
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'agent-workflow'


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / 'scripts' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


scan = load_script('workflow_scan')
upgrade = load_script('workflow_upgrade')


def command(argv, cwd=None, env=None):
    return subprocess.run([str(a) for a in argv], cwd=cwd, env=env,
                          capture_output=True, text=True, encoding='utf-8', errors='replace')


def git(repo, *args):
    result = command(['git', '-C', repo, *args])
    if result.returncode:
        raise AssertionError(result.stderr)
    return result.stdout.strip()


def shell_path():
    native = shutil.which('sh')
    if native:
        return native
    git_exe = Path(shutil.which('git'))
    candidate = git_exe.parent.parent / 'bin' / 'sh.exe'
    if candidate.is_file():
        return str(candidate)
    raise RuntimeError('需要 POSIX sh；Windows 使用 Git Bash')


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='workflow-tests-')
        self.base = Path(self.temp.name)

    def tearDown(self):
        # Git objects 在 Windows 可能唯讀；只放寬本 fixture 檔案再清理。
        for path in self.base.rglob('*'):
            if path.is_file() and not path.is_symlink():
                path.chmod(0o700)
        self.temp.cleanup()

    def repo(self, name='repo'):
        repo = self.base / name
        repo.mkdir(parents=True)
        git(repo, 'init', '-q')
        git(repo, 'config', 'user.email', 'fixture@example.invalid')
        git(repo, 'config', 'user.name', 'Fixture')
        git(repo, 'config', 'core.autocrlf', 'false')
        return repo

    def workflow(self, repo, stage='build', blocker='無', top='無', crlf=False):
        template, version, _ = upgrade.extract_online_template(SKILL)
        (repo / 'AGENTS.md').write_bytes(template.replace(
            f'Playbook-Version: {version}'.encode(), f'Playbook-Version: {version-1}'.encode()))
        text = (f'# Memory\n\n## A. 目前狀態\n- 目前階段: {stage}\n'
                '- 最後更新: 2020-01-01 00:00 / 當時階段: build\n'
                '- 交接基準 commit: deadbee old\n- 進行中任務: 保留任務\n'
                f'- 阻塞點: {blocker}\n- 已解除: 無\n\n## F. 交接日誌\n\n'
                f'### 2020-01-01 00:00 [build] Fixture\n\n- 下一個 agent 該做什麼: {top}\n')
        (repo / 'LLM_MEMORY.md').write_bytes(text.replace('\n', '\r\n' if crlf else '\n').encode())
        (repo / 'COMPONENT_MAP.md').write_text('## 0. 六十秒進入狀況\n', encoding='utf-8')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', 'fixture')
        return repo


class InstallerTests(Sandbox):
    def setUp(self):
        super().setUp()
        self.source = self.base / 'source'
        (self.source / 'scripts').mkdir(parents=True)
        self.skill = self.source / 'skills' / 'demo'
        self.skill.mkdir(parents=True)
        (self.skill / 'SKILL.md').write_text('fixture', encoding='utf-8')
        shutil.copyfile(ROOT / 'scripts/install_local_skills.sh', self.source / 'scripts/install.sh')
        self.target = self.base / 'installed'

    def install(self, *args, target=None, env=None):
        return command([shell_path(), self.source / 'scripts/install.sh', '--target',
                        target or self.target, *args], env=env)

    def test_copy_and_uninstall(self):
        self.assertEqual(self.install('--copy').returncode, 0)
        self.assertTrue((self.target / 'demo/.agent-workflow-source').is_file())
        self.assertEqual(self.install('--uninstall').returncode, 0)
        self.assertFalse((self.target / 'demo').exists())
        self.assertTrue((self.skill / 'SKILL.md').is_file())

    def test_overlap_cannot_force(self):
        for target in (self.source / 'skills', self.source, self.skill / 'nested'):
            result = self.install('--copy', '--force', target=target)
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertTrue((self.skill / 'SKILL.md').is_file())

    def test_symlink_reinstall_uninstall(self):
        self.target.mkdir()
        try:
            (self.target / 'demo').symlink_to(self.skill, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f'OS 不允許 symlink: {exc}')
        result = self.install('--link')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('[LINKED]', result.stdout)
        self.assertTrue((self.target / 'demo').is_symlink())
        result = self.install('--copy')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('[COPIED]', result.stdout)
        self.assertFalse((self.target / 'demo').is_symlink())
        self.assertEqual(self.install('--uninstall').returncode, 0)
        self.assertTrue((self.skill / 'SKILL.md').is_file())

    def test_target_alias_overlap(self):
        alias = self.base / 'alias'
        try:
            alias.symlink_to(self.source / 'skills', target_is_directory=True)
        except OSError as exc:
            self.skipTest(f'OS 不允許 symlink: {exc}')
        self.assertNotEqual(self.install('--force', target=alias).returncode, 0)
        self.assertTrue((self.skill / 'SKILL.md').exists())

    def test_foreign_preserved(self):
        (self.target / 'demo').mkdir(parents=True)
        (self.target / 'demo/keep').write_text('keep')
        self.assertEqual(self.install('--copy').returncode, 0)
        self.assertTrue((self.target / 'demo/keep').exists())

    def test_copy_failure_preserves_existing_install(self):
        self.assertEqual(self.install('--copy').returncode, 0)
        (self.target / 'demo/keep').write_text('old install')
        shim = self.base / 'shim'
        shim.mkdir()
        (shim / 'cp').write_text('#!/bin/sh\nexit 91\n')
        (shim / 'cp').chmod(0o755)
        result = command([shell_path(), '-c',
                          'shim=$(cd "$1" && pwd); PATH="$shim:$PATH"; export PATH; sh "$2" --copy --target "$3"',
                          'fixture', shim, self.source / 'scripts/install.sh', self.target])
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.target / 'demo/keep').read_text(), 'old install')
        self.assertEqual(list(self.target.glob('.agent-install.*')), [])

    def test_force_file_replacement(self):
        self.target.mkdir()
        (self.target / 'demo').write_text('foreign')
        self.assertEqual(self.install('--copy', '--force').returncode, 0)
        self.assertTrue((self.target / 'demo/SKILL.md').is_file())

    def test_orphan_pruning(self):
        self.assertEqual(self.install('--copy').returncode, 0)
        (self.skill / 'SKILL.md').unlink()
        self.assertEqual(self.install('--uninstall').returncode, 0)
        self.assertFalse((self.target / 'demo').exists())

    def install_with_shim(self, shim):
        return command([shell_path(), '-c',
                        'shim=$(cd "$1" && pwd); PATH="$shim:$PATH"; export PATH; sh "$2" --target "$3"',
                        'fixture', shim, self.source / 'scripts/install.sh', self.target])

    def test_permanent_no_symlink_install_update_status_uninstall(self):
        # 不依 OS 權限；固定模擬權限拒絕與 MSYS2 深複製兩條 fallback。
        shim = self.base / 'shim'
        shim.mkdir()
        for behavior in ('exit 1', 'shift; cp -R "$1" "$2"'):
            with self.subTest(behavior=behavior):
                (shim / 'ln').write_text('#!/bin/sh\n' + behavior + '\n')
                (shim / 'ln').chmod(0o755)
                result = self.install_with_shim(shim)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn('[COPIED]', result.stdout)
                self.assertTrue((self.target / 'demo/.agent-workflow-source').is_file())
                self.assertFalse((self.target / 'demo').is_symlink())
                (self.skill / 'SKILL.md').write_text('updated content')
                (self.target / 'demo/obsolete').write_text('old')
                result = self.install_with_shim(shim)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual((self.target / 'demo/SKILL.md').read_text(), 'updated content')
                self.assertFalse((self.target / 'demo/obsolete').exists())
                self.assertIn('[COPY]', self.install('--status').stdout)
                self.assertEqual(self.install('--uninstall').returncode, 0)
                self.assertFalse((self.target / 'demo').exists())
                self.assertTrue((self.skill / 'SKILL.md').exists())
                self.assertEqual(list(self.target.glob('.agent-install.*')), [])

    def test_link_denied_and_copy_failed_preserves_old_install(self):
        self.assertEqual(self.install('--copy').returncode, 0)
        (self.target / 'demo/keep').write_text('old install')
        shim = self.base / 'shim'
        shim.mkdir()
        for name in ('ln', 'cp'):
            (shim / name).write_text('#!/bin/sh\nexit 91\n')
            (shim / name).chmod(0o755)
        result = self.install_with_shim(shim)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.target / 'demo/keep').read_text(), 'old install')
        self.assertTrue((self.target / 'demo/.agent-workflow-source').is_file())
        self.assertEqual(list(self.target.glob('.agent-install.*')), [])


class ScannerTests(Sandbox):
    def test_local_parent_online_child(self):
        latest = scan.read_latest_versions(SKILL)
        child = self.workflow(self.repo('local/child'))
        (child.parent / 'AGENTS.md').write_text(
            f"<!-- Playbook-Version: {latest['local']} -->\n<!-- Playbook-Variant: local -->"
        )
        (child.parent / 'LLM_MEMORY.md').write_text('fixture')
        rows = scan.scan_repo_or_dir(child.parent, latest)
        row = next(r for r in rows if 'child' in r)
        self.assertNotIn('MISMATCH', row)
        self.assertIn('UPGRADE', row)

    def test_nested_repo_uses_own_hooks(self):
        latest = scan.read_latest_versions(SKILL)
        outer = self.workflow(self.repo())
        child = self.workflow(self.repo('repo/child'))
        git(outer, 'config', 'core.hooksPath', 'outer-hooks')
        git(child, 'config', 'core.hooksPath', 'child-hooks')
        rows = scan.scan_repo_or_dir(outer, latest)
        row = next(r for r in rows if 'child' in r)
        self.assertIn('child-hooks', row)
        self.assertNotIn('outer-hooks', row)


class UpgradeTests(Sandbox):
    def run_upgrade(self, repo, apply=True, now='2030-01-01 12:00'):
        template, version, lines = upgrade.extract_online_template(SKILL)
        args = argparse.Namespace(apply=apply, force_overwrite_custom=False,
                                  allow_bloat=False, tool='Test', reason='測試升版')
        return upgrade.process_dir(repo, upgrade.find_git_root(repo), template, version,
                                   lines, args, now)

    def test_dry_run_no_writes(self):
        repo = self.workflow(self.repo())
        before = (repo / 'LLM_MEMORY.md').read_bytes()
        result = self.run_upgrade(repo, apply=False)
        self.assertEqual(result[0], 'DRY-RUN', result)
        self.assertEqual((repo / 'LLM_MEMORY.md').read_bytes(), before)
        self.assertFalse((repo / 'CLAUDE.md').exists())
        self.assertEqual(upgrade.run_git(repo, 'config', '--get', 'core.hooksPath')[1], '')

    def test_stage_and_missing_assets(self):
        for stage in ('plan', 'build', 'maintain'):
            with self.subTest(stage=stage):
                repo = self.workflow(self.repo(stage), stage=stage)
                result = self.run_upgrade(repo)
                self.assertEqual(result[0], 'UPGRADED', result)
                memory = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
                self.assertIn(f'當時階段: {stage}', memory)
                self.assertIn(f'[{stage}] Test', memory)
                self.assertIn('進行中任務: 保留任務', memory)
                for name in ('CLAUDE.md', 'GEMINI.md', '.gitattributes',
                             'scripts/hooks/pre-commit', 'scripts/hooks/commit-msg'):
                    self.assertTrue((repo / name).is_file(), name)
                    self.assertIn(name, result[3])
                self.assertEqual(git(repo, 'config', '--get', 'core.hooksPath'), 'scripts/hooks')

    def test_multiline_pending_preserves_base_and_all_content(self):
        repo = self.workflow(self.repo(), blocker='環境待處理\n  1. 已結案：舊項\n  2. 需要審閱：保留這筆',
                             top='本次改動需要審閱：第一行\n  第二行不可丟\n  第三行風險')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        memory = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        block = upgrade.memory_field(memory, '阻塞點').group(2)
        self.assertIn('第二行不可丟', block)
        self.assertIn('第三行風險', block)
        self.assertIn('已結案：舊項', block)
        self.assertIn('需要審閱：保留這筆', block)
        self.assertIn('交接基準 commit: deadbee old', memory)
        self.assertIn('PENDING_REVIEW', result[2])
        for line in memory.splitlines():
            self.assertEqual(line, line.rstrip(' \t'), f'trailing whitespace: {line!r}')

    def test_push_down_from_empty_blocker_no_trailing_whitespace(self):
        repo = self.workflow(self.repo(), blocker='無', top='本次改動需要審閱：驗無尾端空白')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        memory = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        self.assertIn('- 阻塞點:\n  - 2020-01-01 00:00 需要審閱', memory)
        self.assertNotIn('- 阻塞點: \n', memory)
        self.assertNotIn('\n\n- 已解除:', memory)
        for line in memory.splitlines():
            self.assertEqual(line, line.rstrip(' \t'), f'trailing whitespace: {line!r}')
        block = upgrade.memory_field(memory, '阻塞點')
        self.assertIsNotNone(block)
        self.assertIn('驗無尾端空白', block.group(2))

    def test_blocker_only_pending(self):
        repo = self.workflow(self.repo(), blocker='無環境障礙\n  - 待審：code')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('base=keep:deadbee', result[2])

    def test_custom_text_overwrites_truthfully(self):
        repo = self.workflow(self.repo())
        with (repo / 'AGENTS.md').open('a', encoding='utf-8') as stream:
            stream.write('\n## Custom\n自訂條文測試\n')
        git(repo, 'add', 'AGENTS.md')
        git(repo, 'commit', '-qm', 'custom')
        old_hash = git(repo, 'log', '-1', '--format=%h', '--', 'AGENTS.md')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        memory = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        self.assertNotIn('無模板外自訂規則', memory)
        self.assertIn(old_hash, memory)
        self.assertEqual((repo / 'AGENTS.md').read_bytes(), upgrade.extract_online_template(SKILL)[0])

    def test_existing_default_hooks_preserved(self):
        repo = self.workflow(self.repo())
        hook = repo / '.git/hooks/pre-commit'
        hook.write_text('#!/bin/sh\nexit 0\n')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('EXISTING_GIT_HOOKS', result[2])
        self.assertEqual(upgrade.run_git(repo, 'config', '--get', 'core.hooksPath')[1], '')
        self.assertEqual(hook.read_text(), '#!/bin/sh\nexit 0\n')

    def test_custom_config_and_assets_preserved(self):
        repo = self.workflow(self.repo())
        git(repo, 'config', 'core.hooksPath', 'custom-hooks')
        (repo / 'CLAUDE.md').write_text('custom adapter')
        (repo / 'scripts/hooks').mkdir(parents=True)
        (repo / 'scripts/hooks/pre-commit').write_text('custom hook')
        (repo / '.gitattributes').write_text('*.txt text\n')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertEqual(git(repo, 'config', '--get', 'core.hooksPath'), 'custom-hooks')
        self.assertEqual((repo / 'CLAUDE.md').read_text(), 'custom adapter')
        self.assertEqual((repo / 'scripts/hooks/pre-commit').read_text(), 'custom hook')
        self.assertIn('*.txt text\n', (repo / '.gitattributes').read_text())

    def test_missing_map_warns(self):
        repo = self.workflow(self.repo())
        (repo / 'COMPONENT_MAP.md').unlink()
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('NO_COMPONENT_MAP', result[2])

    def test_up_to_date_still_repairs_assets(self):
        repo = self.workflow(self.repo())
        (repo / 'AGENTS.md').write_bytes(upgrade.extract_online_template(SKILL)[0])
        git(repo, 'add', 'AGENTS.md')
        git(repo, 'commit', '-qm', 'latest')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertTrue((repo / 'scripts/hooks/commit-msg').is_file())
        self.assertEqual(self.run_upgrade(repo)[0], 'UP_TO_DATE')

    def test_dirty_agents_no_partial_write(self):
        repo = self.workflow(self.repo())
        with (repo / 'AGENTS.md').open('a') as stream:
            stream.write('\ndirty\n')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'HOLD:DIRTY_AGENTS', result)
        self.assertFalse((repo / 'scripts/hooks').exists())

    def test_crlf_memory_preserved(self):
        repo = self.workflow(self.repo(), crlf=True)
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        raw = (repo / 'LLM_MEMORY.md').read_bytes()
        self.assertNotIn(b'\n', raw.replace(b'\r\n', b''))

    def test_nested_cli_staging_uses_separate_repos(self):
        outer = self.workflow(self.repo())
        child = self.workflow(self.repo('repo/child'))
        result = command([sys.executable, SKILL / 'scripts/workflow_upgrade.py', outer,
                          '--apply', '--now', '2030-01-01 12:00'])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(str(child.resolve()), result.stdout)
        self.assertEqual(result.stdout.count('commit -m'), 2)
        self.assertNotIn('[maintain]', result.stdout)

    def test_bad_stage_no_writes(self):
        for bad in ('unknown', '未宣告(僅使用者可宣告)', '[plan / build / maintain 擇一]', 'plan / build'):
            with self.subTest(bad=bad):
                repo = self.workflow(self.repo(f'bad-{abs(hash(bad)) % 10000}'), stage=bad)
                self.assertEqual(self.run_upgrade(repo)[0], 'HOLD:MEM_FORMAT')
                self.assertFalse((repo / 'CLAUDE.md').exists())

    def test_stage_annotations_and_markdown_accepted(self):
        cases = [
            ('plan（2026-11-17 初始預設）', 'plan'),
            ('build(2026-08-12 宣告)', 'build'),
            ('**plan**（已結案）', 'plan'),
            ('**[build]** 建置階段', 'build'),
            ('**[build]**', 'build'),
            ('**build（2026-07-22 宣告）**', 'build'),
            ('maintain（使用者宣告）', 'maintain'),
        ]
        for idx, (raw_stage, expected) in enumerate(cases):
            with self.subTest(raw_stage=raw_stage):
                repo = self.workflow(self.repo(f'ann-{idx}'), stage=raw_stage)
                result = self.run_upgrade(repo)
                self.assertEqual(result[0], 'UPGRADED', result)
                memory = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
                self.assertIn(f'當時階段: {expected}', memory)
                self.assertIn(f'[{expected}] Test', memory)

    def test_bloat_holds_without_auxiliary_writes(self):
        repo = self.workflow(self.repo(), top='本次改動需要審閱：' + '長' * 5500)
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'HOLD:BLOAT', result)
        self.assertFalse((repo / 'CLAUDE.md').exists())

    def test_legacy_and_abnormal_agents_hold(self):
        for name, text in [('legacy', '\n## 5. 專案技術脈絡\n尚未搬遷值\n'), ('small', '')]:
            repo = self.workflow(self.repo(name))
            if name == 'legacy':
                with (repo / 'AGENTS.md').open('a', encoding='utf-8') as stream:
                    stream.write(text)
            else:
                (repo / 'AGENTS.md').write_text('<!-- Playbook-Version: 16 -->\n<!-- Playbook-Variant: online -->')
            git(repo, 'add', 'AGENTS.md')
            git(repo, 'commit', '-qm', 'fixture abnormal')
            self.assertEqual(self.run_upgrade(repo)[0], 'HOLD:CUSTOM')
            self.assertFalse((repo / 'CLAUDE.md').exists())

    def test_child_only_does_not_write_parent_assets(self):
        repo = self.repo()
        child = repo / 'workflow'
        child.mkdir()
        self.workflow(child)
        result = self.run_upgrade(child)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('ROOT_HOOKS_MISSING', result[2])
        self.assertFalse((repo / 'scripts').exists())
        self.assertFalse((repo / '.gitattributes').exists())

    def test_invalid_pending_base_holds(self):
        repo = self.workflow(self.repo(), blocker='需要審閱：code')
        memory = repo / 'LLM_MEMORY.md'
        memory.write_text(memory.read_text(encoding='utf-8').replace('deadbee old', 'unknown'), encoding='utf-8')
        self.assertEqual(self.run_upgrade(repo)[0], 'HOLD:BASELINE')

    def test_v19_pure_sync_leaves_memory_untouched_and_passes_hook(self):
        repo = self.workflow(
            self.repo(), stage='未宣告', blocker='需要審閱：舊專案待審',
            top='本次改動需要審閱：' + '長' * 5500,
        )
        # 預先安裝 v19 雙 hook、.gitattributes 與轉接頭（模擬已同步過 v19 hook 的倉）
        (repo / 'CLAUDE.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / 'GEMINI.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        (repo / 'scripts/hooks').mkdir(parents=True)
        for name in ('pre-commit', 'commit-msg'):
            shutil.copyfile(ROOT / 'scripts/hooks' / name, repo / 'scripts/hooks' / name)
            (repo / 'scripts/hooks' / name).chmod(0o755)
        git(repo, 'config', 'core.hooksPath', 'scripts/hooks')
        # 故意放無效 baseline（中文描述），確認純憲法同步完全不碰 LLM_MEMORY.md
        mem_path = repo / 'LLM_MEMORY.md'
        mem_path.write_text(mem_path.read_text(encoding='utf-8').replace('deadbee old', '（初始提交無 hash）'), encoding='utf-8')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', '[maintain] seed v19 hook')
        before_mem = mem_path.read_bytes()

        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('memory=untouched(v19_exempt)', result[2])
        self.assertEqual(result[3], ['AGENTS.md'])
        self.assertEqual(mem_path.read_bytes(), before_mem)
        self.assertEqual((repo / 'AGENTS.md').read_bytes(), upgrade.extract_online_template(SKILL)[0])
        # 驗證真實 v19 pre-commit hook 放行純 AGENTS.md commit
        git(repo, 'add', '--', *result[3])
        commit_res = command(['git', '-C', repo, 'commit', '-m', '[maintain] 同步憲法至最新版'])
        self.assertEqual(commit_res.returncode, 0, commit_res.stderr + commit_res.stdout)

    def test_old_standard_pre_commit_auto_upgraded(self):
        repo = self.workflow(self.repo())
        (repo / 'scripts/hooks').mkdir(parents=True)
        (repo / 'scripts/hooks/pre-commit').write_text(
            '#!/bin/sh\n# 強制要求每次 commit 都要更新 LLM_MEMORY.md\nexit 0\n', encoding='utf-8'
        )
        (repo / 'scripts/hooks/commit-msg').write_text('#!/bin/sh\nexit 0\n', encoding='utf-8')
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', 'seed old hook')

        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('scripts/hooks/pre-commit', result[3])
        self.assertIn('LLM_MEMORY.md', result[3])
        self.assertIn('AGENTS.md|CLAUDE.md|GEMINI.md', (repo / 'scripts/hooks/pre-commit').read_text(encoding='utf-8'))

    def test_custom_hooks_path_does_not_skip_memory(self):
        repo = self.workflow(self.repo())
        (repo / 'CLAUDE.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / 'GEMINI.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        (repo / 'scripts/hooks').mkdir(parents=True)
        for name in ('pre-commit', 'commit-msg'):
            shutil.copyfile(ROOT / 'scripts/hooks' / name, repo / 'scripts/hooks' / name)
        git(repo, 'config', 'core.hooksPath', 'custom-hooks')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', '[build] seed custom hooksPath with v19 scripts')

        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertNotIn('memory=untouched(v19_exempt)', result[2])
        self.assertIn('LLM_MEMORY.md', result[3])
        self.assertIn('CUSTOM_HOOKSPATH:custom-hooks', result[2])

    def test_monorepo_root_hook_upgrade_dry_run_matches_apply(self):
        repo = self.workflow(self.repo())
        sub = repo / 'sub'
        sub.mkdir()
        self.workflow(sub, top='本次改動需要審閱：' + '長' * 5500)
        for wf in (repo, sub):
            (wf / 'CLAUDE.md').write_text('@./AGENTS.md\n', encoding='utf-8')
            (wf / 'GEMINI.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        (repo / 'scripts/hooks').mkdir(parents=True)
        (repo / 'scripts/hooks/pre-commit').write_text(
            '#!/bin/sh\n# 強制要求每次 commit 都要更新 LLM_MEMORY.md\nexit 0\n', encoding='utf-8'
        )
        (repo / 'scripts/hooks/commit-msg').write_text('#!/bin/sh\nexit 0\n', encoding='utf-8')
        git(repo, 'config', 'core.hooksPath', 'scripts/hooks')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', '[build] seed monorepo old root hook')
        sub_mem_before = (sub / 'LLM_MEMORY.md').read_bytes()

        dry = command([sys.executable, SKILL / 'scripts/workflow_upgrade.py', repo,
                       '--dry-run', '--now', '2030-01-01 12:00'])
        self.assertEqual(dry.returncode, 0, dry.stdout + dry.stderr)
        sub_dry_line = next(ln for ln in dry.stdout.splitlines() if '/sub' in ln)
        self.assertIn('[DRY-RUN', sub_dry_line)
        self.assertIn('memory=untouched(v19_exempt)', sub_dry_line)

        applied = command([sys.executable, SKILL / 'scripts/workflow_upgrade.py', repo,
                           '--apply', '--now', '2030-01-01 12:00'])
        self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
        sub_apply_line = next(ln for ln in applied.stdout.splitlines() if '/sub' in ln)
        self.assertIn('[UPGRADED', sub_apply_line)
        self.assertIn('memory=untouched(v19_exempt)', sub_apply_line)
        self.assertEqual((sub / 'LLM_MEMORY.md').read_bytes(), sub_mem_before)

    def test_early_v19_pre_commit_without_helper_auto_upgraded(self):
        repo = self.workflow(self.repo())
        (repo / 'CLAUDE.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / 'GEMINI.md').write_text('@./AGENTS.md\n', encoding='utf-8')
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        (repo / 'scripts/hooks').mkdir(parents=True)
        (repo / 'scripts/hooks/pre-commit').write_text(
            '#!/bin/sh\n# 強制要求每次 commit 都要更新\ndirs=$(\n  case "$b" in\n    AGENTS.md|CLAUDE.md|GEMINI.md) ;;\n  esac\n)\n',
            encoding='utf-8',
        )
        shutil.copyfile(ROOT / 'scripts/hooks/commit-msg', repo / 'scripts/hooks/commit-msg')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', 'seed early v19 hook')

        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertIn('scripts/hooks/pre-commit', result[3])
        self.assertIn('LLM_MEMORY.md', result[3])
        self.assertIn('is_exempt_const_file', (repo / 'scripts/hooks/pre-commit').read_text(encoding='utf-8'))

    def test_in_repo_symlink_parent_holds_aux(self):
        repo = self.workflow(self.repo())
        outside = self.base / 'outside'
        outside.mkdir()
        try:
            (repo / 'scripts').symlink_to(outside, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f'OS 不允許 symlink: {exc}')
        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'HOLD:AUX', result)
        self.assertFalse((outside / 'hooks').exists())


class AgentCouncilSkillTests(unittest.TestCase):
    """agent-council：SKILL.md 契約、零漂移、離線自足副本與安裝（假 CLI，零額度）。"""
    COUNCIL = ROOT / 'skills' / 'agent-council'
    FAKE = ROOT / 'Model_Council' / 'tests' / 'fake_bin'

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.copy = self.base / 'agent-council'
        shutil.copytree(self.COUNCIL, self.copy, ignore=shutil.ignore_patterns('__pycache__'))
        state = self.base / 'state'
        state.mkdir()
        (self.base / 'scen.json').write_text('{"claude": [], "gemini": []}', encoding='utf-8')
        self.env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', FAKE_STATE=str(state),
                        FAKE_SCENARIO=str(self.base / 'scen.json'),
                        COUNCIL_CLAUDE_BIN=str(self.FAKE / ('claude.cmd' if os.name == 'nt' else 'claude')),
                        COUNCIL_AGY_BIN=str(self.FAKE / ('agy.cmd' if os.name == 'nt' else 'agy')),
                        COUNCIL_DEFAULTS_FILE=str(self.base / 'no-defaults'))

    def tearDown(self):
        self.tmp.cleanup()

    def council(self, *args):
        return command(['sh', self.copy / 'council.sh', *args], env=self.env)

    def test_skill_md_contract(self):
        text = (self.COUNCIL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\nname: agent-council\n'))
        self.assertIn('[會審]', text)
        # D40：§2.1 判準只認目標倉憲法 Council Review 條，skill 不得重抄
        self.assertIn('Council Review', text)
        self.assertNotIn('unresolved `blocking` -> Pass', text)

    def test_constitution_single_source(self):
        # v20 D47：Council Review 條只在 Online 模板 §2.1；LOCAL 不動（3A）；SKILL 引用之條名須真實存在
        online = (ROOT / 'src/AI_AGENT_Playbook_Online.md').read_text(encoding='utf-8')
        local = (ROOT / 'src/AI_AGENT_Playbook_LOCAL.md').read_text(encoding='utf-8')
        tpl = online.split('### 模板 1', 1)[1].split('### 模板 2', 1)[0]
        sec = tpl.split('### 2.1 Review Loop', 1)[1].split('## 3.', 1)[0]
        self.assertIn('- **Council Review**:', sec)
        self.assertIn('sole exception: Council Review below', sec)
        self.assertNotIn('Council Review', local.split('### 模板 1', 1)[1].split('### 模板 2', 1)[0])
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertIn('- **Council Review**:', agents)

    def test_sync_zero_drift(self):
        result = command(['sh', ROOT / 'scripts/sync_skills.sh', '--check'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('skills/agent-council/lib/council.py', result.stdout)
        for name in ('council.sh', 'lib/council.py', 'schemas/review.json', 'prompts/review.md'):
            self.assertTrue((self.COUNCIL / name).is_file(), name)

    def test_copy_runs_offline_list_and_check(self):
        listed = self.council('list')
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn('gemini-4-neon-low', listed.stdout)
        self.assertNotIn('orchestrator\t', listed.stdout)
        self.assertNotIn('claude-opus-5-5-high', listed.stdout)
        ok = self.council('check', '--model-c', 'sonnet', '--effort-c', 'low', '--model-a', 'gemini-4-neon-low')
        self.assertEqual(ok.returncode, 0, ok.stderr)
        # D4：A 側禁經 agy 呼 Claude；D9：缺參數不得自帶預設
        bad = self.council('check', '--model-c', 'sonnet', '--effort-c', 'low', '--model-a', 'claude-opus-5-5-high')
        self.assertEqual(bad.returncode, 2)
        missing = self.council('check', '--model-a', 'gemini-4-neon-low')
        self.assertEqual(missing.returncode, 2)
        self.assertEqual(self.council('defaults').returncode, 1)
        self.assertEqual(list(self.copy.rglob('__pycache__')), [])

    def test_install_copy_includes_council(self):
        target = self.base / 'target'
        result = command(['sh', ROOT / 'scripts/install_local_skills.sh', '--copy', '--target', target])
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ('agent-workflow', 'agent-git-sync', 'agent-council'):
            self.assertTrue((target / name / 'SKILL.md').is_file(), name)
        self.assertTrue((target / 'agent-council/council.sh').is_file())


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    unittest.main()
