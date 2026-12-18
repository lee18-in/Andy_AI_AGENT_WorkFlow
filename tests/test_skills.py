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
mig = load_script('_l1_migrate')
check = load_script('workflow_check')

# 通用升版機制測試用「假下一版」skill 副本：模板版號 +1（內容同），fixture 取 latest 版，
# 使 vN→vN+1 不落入 v21→v22 記憶遷移閘（遷移另由 L1MigrationTests 以真 SKILL 測）。
_FAKE_TMP = tempfile.TemporaryDirectory(prefix='fake-skill-')
FAKE_SKILL = Path(_FAKE_TMP.name) / 'agent-workflow'
shutil.copytree(SKILL, FAKE_SKILL, ignore=shutil.ignore_patterns('__pycache__'))
_tpl = FAKE_SKILL / 'templates/online/AGENTS.md.tmpl'
_real = upgrade.extract_online_template(SKILL)[1]
_tpl.write_bytes(_tpl.read_bytes().replace(f'Playbook-Version: {_real}'.encode(),
                                           f'Playbook-Version: {_real + 1}'.encode()))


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
        template, version, _ = upgrade.extract_online_template(FAKE_SKILL)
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
        latest = scan.read_latest_versions(FAKE_SKILL)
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
        latest = scan.read_latest_versions(FAKE_SKILL)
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
        template, version, lines = upgrade.extract_online_template(FAKE_SKILL)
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
        self.assertEqual((repo / 'AGENTS.md').read_bytes(), upgrade.extract_online_template(FAKE_SKILL)[0])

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
        (repo / 'AGENTS.md').write_bytes(upgrade.extract_online_template(FAKE_SKILL)[0])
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
        result = command([sys.executable, FAKE_SKILL / 'scripts/workflow_upgrade.py', outer,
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
        self.assertEqual((repo / 'AGENTS.md').read_bytes(), upgrade.extract_online_template(FAKE_SKILL)[0])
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

    def test_standard_hooks_behind_hook_rev_auto_upgraded(self):
        repo = self.workflow(self.repo())
        (repo / '.gitattributes').write_text('scripts/hooks/* text eol=lf\n', encoding='utf-8')
        (repo / 'scripts/hooks').mkdir(parents=True)
        for name in ('pre-commit', 'commit-msg'):
            cur = (ROOT / 'scripts/hooks' / name).read_text(encoding='utf-8')
            self.assertEqual(upgrade.hook_rev(cur), 1)
            # 模擬 D52 前／無 hook-rev 之標準 hook
            old = ''.join(ln for ln in cur.splitlines(True) if not ln.startswith('# hook-rev:'))
            (repo / 'scripts/hooks' / name).write_text(old, encoding='utf-8')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', 'seed hooks without hook-rev')

        result = self.run_upgrade(repo)
        self.assertEqual(result[0], 'UPGRADED', result)
        for name in ('pre-commit', 'commit-msg'):
            self.assertIn(f'scripts/hooks/{name}', result[3])
            self.assertEqual((repo / 'scripts/hooks' / name).read_bytes(),
                             (ROOT / 'scripts/hooks' / name).read_bytes())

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

        dry = command([sys.executable, FAKE_SKILL / 'scripts/workflow_upgrade.py', repo,
                       '--dry-run', '--now', '2030-01-01 12:00'])
        self.assertEqual(dry.returncode, 0, dry.stdout + dry.stderr)
        sub_dry_line = next(ln for ln in dry.stdout.splitlines() if '/sub' in ln)
        self.assertIn('[DRY-RUN', sub_dry_line)
        self.assertIn('memory=untouched(v19_exempt)', sub_dry_line)

        applied = command([sys.executable, FAKE_SKILL / 'scripts/workflow_upgrade.py', repo,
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
                        COUNCIL_CLAUDE_BIN=str(self.FAKE / ('claude.py' if os.name == 'nt' else 'claude')),
                        COUNCIL_AGY_BIN=str(self.FAKE / ('agy.py' if os.name == 'nt' else 'agy')),
                        COUNCIL_DEFAULTS_FILE=str(self.base / 'no-defaults'),
                        COUNCIL_RUNS_FILE=str(self.base / 'runs.jsonl'))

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
        tpl = (ROOT / 'src/templates/online/AGENTS.md.tmpl').read_text(encoding='utf-8')
        local = (ROOT / 'src/templates/local/AGENTS.md.tmpl').read_text(encoding='utf-8')
        sec = tpl.split('### 2.1 Review Loop', 1)[1].split('## 3.', 1)[0]
        self.assertIn('- **Council Review**:', sec)
        self.assertIn('sole exception: Council Review below', sec)
        self.assertNotIn('Council Review', local)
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


class HandoverTests(Sandbox):
    SCRIPT = SKILL / 'scripts' / 'handover.py'

    def run_ho(self, *args):
        return command([sys.executable, self.SCRIPT, *args])

    def _init_online(self, name='ho', stage='build', blocker='無', top='無', crlf=False):
        repo = self.repo(name)
        self.workflow(repo, stage=stage, blocker=blocker, top=top, crlf=crlf)
        (repo / 'COMPONENT_MAP.md').write_text('# Map\n\n## 0. 六十秒進入狀況\n- ok\n', encoding='utf-8')
        git(repo, 'add', 'AGENTS.md', 'LLM_MEMORY.md', 'COMPONENT_MAP.md')
        git(repo, 'commit', '-q', '-m', '[build] init')
        head = git(repo, 'log', '-1', '--format=%h %s')
        llm = repo / 'LLM_MEMORY.md'
        raw = llm.read_bytes().replace(b'deadbee old', head.encode('utf-8'))
        llm.write_bytes(raw)
        git(repo, 'add', 'LLM_MEMORY.md')
        git(repo, 'commit', '-q', '-m', '[build] set base')
        return repo

    def test_start_dry_run_no_write_and_write_idempotent(self):
        repo = self._init_online('s1')
        llm = repo / 'LLM_MEMORY.md'
        orig_bytes = llm.read_bytes()
        orig_mtime = llm.stat().st_mtime_ns
        r = self.run_ho('start', repo, '--now', '2026-12-09 16:00')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(llm.read_bytes(), orig_bytes)
        self.assertEqual(llm.stat().st_mtime_ns, orig_mtime)

        r2 = self.run_ho('start', repo, '--write', '--now', '2026-12-09 16:00')
        self.assertEqual(r2.returncode, 0, r2.stderr)
        head = git(repo, 'log', '-1', '--format=%h %s')
        self.assertIn(f'- 交接基準 commit: {head}', llm.read_text(encoding='utf-8'))
        self.assertIn('- 最後更新: 2020-01-01 00:00', llm.read_text(encoding='utf-8'))
        r3 = self.run_ho('start', repo, '--write', '--now', '2026-12-09 16:01')
        self.assertEqual(r3.returncode, 0)
        self.assertIn('already up-to-date', r3.stdout)

    def test_start_pending_review_hold_and_backlog_dedup(self):
        repo = self._init_online(
            's2',
            top='本次改動需要審閱：`git diff abc1234..HEAD` 核對。',
            blocker='2020-01-01 00:00 需要審閱（基準 `abc1234..HEAD`）',
        )
        r = self.run_ho('start', repo, '--write', '--now', '2026-12-09 16:00')
        self.assertEqual(r.returncode, 3)
        self.assertIn('HOLD:PENDING_REVIEW', r.stdout)
        self.assertNotIn('BACKLOG>=2', r.stdout)

        # Distinct second blocker triggers BACKLOG>=2
        llm = repo / 'LLM_MEMORY.md'
        txt = llm.read_text(encoding='utf-8').replace(
            '2020-01-01 00:00 需要審閱（基準 `abc1234..HEAD`）',
            '\n  - 2019-12-31 23:00 需要審閱（基準 `1111111..HEAD`）',
        )
        llm.write_text(txt, encoding='utf-8')
        git(repo, 'add', 'LLM_MEMORY.md')
        git(repo, 'commit', '-q', '-m', '[build] add second blocker')
        r2 = self.run_ho('start', repo, '--now', '2026-12-09 16:00')
        self.assertEqual(r2.returncode, 3)
        self.assertIn('WARN:BACKLOG>=2', r2.stdout)

    def test_start_dirty_scope_and_nested_exclusion(self):
        repo = self._init_online('s3')
        child = repo / 'sub'
        child.mkdir()
        self.workflow(child, stage='build')
        # Dirty inside nested child must NOT block root start
        (child / 'foo.txt').write_text('dirty child\n', encoding='utf-8')
        r = self.run_ho('start', repo, '--now', '2026-12-09 16:00')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('WARN:OUTSIDE_DIRTY', r.stdout)
        # Dirty in root scope blocks start
        (repo / 'app.py').write_text('x = 1\n', encoding='utf-8')
        r2 = self.run_ho('start', repo, '--write', '--now', '2026-12-09 16:00')
        self.assertEqual(r2.returncode, 3)
        self.assertIn('HOLD:DIRTY_TREE', r2.stdout)

    def test_start_allows_memory_only_dirty_after_resolved_log(self):
        repo = self._init_online('s4', top='本次改動需要審閱：核對。')
        r_log = self.run_ho(
            'log', repo, '--tool', 'Tester', '--resolved', '--write',
            '--done', '審閱通過', '--verify', 'OK', '--next', '無',
            '--now', '2026-12-09 16:00',
        )
        self.assertEqual(r_log.returncode, 0, r_log.stdout + r_log.stderr)
        # Now LLM_MEMORY.md is uncommitted, start --write must succeed with WARN
        r_start = self.run_ho('start', repo, '--write', '--now', '2026-12-09 16:01')
        self.assertEqual(r_start.returncode, 0, r_start.stdout + r_start.stderr)
        self.assertIn('WARN:MEMORY_UNCOMMITTED', r_start.stdout)
        self.assertIn('baseline updated:', r_start.stdout)

    def test_start_local_mode_and_invalid_baseline(self):
        local_dir = self.base / 'local_proj'
        local_dir.mkdir()
        (local_dir / 'AGENTS.md').write_text(
            '<!-- Playbook-Version: 14 -->\n<!-- Playbook-Variant: local -->\n# AGENTS\n',
            encoding='utf-8',
        )
        (local_dir / 'LLM_MEMORY.md').write_text(
            '# Memory\n\n## A. 目前狀態\n- 目前階段: plan\n- 最後更新: 2020-01-01 00:00 / 當時階段: plan\n'
            '- 上一次交接快照: 2020-01-01-plan\n- 阻塞點: 無\n\n## C. 交接日誌\n\n'
            '### 2020-01-01 00:00 [plan] Test\n\n- 完成了什麼: init\n- 驗證方式: ok\n'
            '- 下一個 agent 該做什麼: 無\n- 地雷警告: 無\n',
            encoding='utf-8',
        )
        (local_dir / 'COMPONENT_MAP.md').write_text('# Map\n\n## 0. 六十秒進入狀況\n', encoding='utf-8')
        r = self.run_ho('start', local_dir, '--write', '--now', '2026-12-09 16:00')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('LOCAL mode', r.stdout)

        # Invalid baseline + pending review -> HOLD:BASELINE
        repo = self._init_online('s5', top='本次改動需要審閱：check')
        llm = repo / 'LLM_MEMORY.md'
        llm.write_text(
            llm.read_text(encoding='utf-8').replace(
                git(repo, 'log', '-1', '--format=%h %s'), 'deadbeef0 invalid'
            ),
            encoding='utf-8',
        )
        # Note: prior commit's hash was in baseline, replace with bogus hex
        txt = llm.read_text(encoding='utf-8')
        import re as _re
        txt = _re.sub(r'^- 交接基準 commit:.*$', '- 交接基準 commit: 0000000 bogus', txt, flags=_re.M)
        llm.write_text(txt, encoding='utf-8')
        git(repo, 'add', 'LLM_MEMORY.md')
        git(repo, 'commit', '-q', '-m', '[build] bad base')
        r2 = self.run_ho('start', repo, '--now', '2026-12-09 16:00')
        self.assertEqual(r2.returncode, 3)
        self.assertIn('HOLD:BASELINE', r2.stdout)

    def test_log_preserves_baseline_crlf_and_c_section(self):
        repo = self._init_online('s6', crlf=True)
        llm = repo / 'LLM_MEMORY.md'
        # Switch section header to ## C. 交接日誌 to test dynamic chapter support
        orig = llm.read_bytes().replace('## F. 交接日誌'.encode(), '## C. 交接日誌'.encode())
        llm.write_bytes(orig)
        git(repo, 'add', 'LLM_MEMORY.md')
        git(repo, 'commit', '-q', '-m', '[build] use C section')

        base_line_before = [
            ln for ln in llm.read_text(encoding='utf-8').splitlines()
            if ln.startswith('- 交接基準 commit:')
        ][0]
        r = self.run_ho(
            'log', repo, '--tool', 'Tester', '--review', '--write',
            '--done', '實作完成', '--verify', 'OK', '--next', '核對邏輯',
            '--now', '2026-12-09 16:10',
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        after_raw = llm.read_bytes()
        self.assertIn(b'\r\n', after_raw)
        after_txt = after_raw.decode('utf-8').replace('\r\n', '\n')
        base_line_after = [
            ln for ln in after_txt.splitlines()
            if ln.startswith('- 交接基準 commit:')
        ][0]
        # D25: log NEVER modifies baseline commit
        self.assertEqual(base_line_before, base_line_after)
        self.assertIn('- 最後更新: 2026-12-09 16:10 / 當時階段: build', after_txt)
        self.assertIn('本次改動需要審閱：', after_txt)
        self.assertIn('（核對邏輯）', after_txt)

    def test_log_push_down_idempotent_and_guards(self):
        repo = self._init_online('s7', top='本次改動需要審閱：old check')
        # Missing --push-down / --resolved -> HOLD
        r1 = self.run_ho('log', repo, '--tool', 'Tester', '--write', '--now', '2026-12-09 16:10')
        self.assertEqual(r1.returncode, 3)
        self.assertIn('HOLD:PUSH_DOWN_REQUIRED', r1.stdout)

        # Stage mismatch -> HOLD; takeover allowed (最後更新 keeps declared stage)
        r_bad = self.run_ho('log', repo, '--tool', 'Tester', '--stage', 'plan', '--now', '2026-12-09 16:10')
        self.assertEqual(r_bad.returncode, 3)
        self.assertIn('HOLD:STAGE_MISMATCH', r_bad.stdout)

        # Time order -> HOLD
        r_time = self.run_ho('log', repo, '--tool', 'Tester', '--now', '2020-01-01 00:00')
        self.assertEqual(r_time.returncode, 3)
        self.assertIn('HOLD:TIME_ORDER', r_time.stdout)

        # --push-down with --stage takeover succeeds and preserves blank line before next section
        r2 = self.run_ho(
            'log', repo, '--tool', 'Tester', '--stage', 'takeover', '--push-down', '--write',
            '--done', 'WIP', '--verify', '未驗證', '--next', '繼續',
            '--now', '2026-12-09 16:10',
        )
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        txt = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        self.assertIn('- 最後更新: 2026-12-09 16:10 / 當時階段: build', txt)
        self.assertIn('2020-01-01 00:00 需要審閱', txt)
        self.assertIn('\n- 已解除: 無\n\n## F. 交接日誌', txt)
        self.assertNotIn('- 阻塞點:-', txt)

        # B2: single pushed-down pending review + non-pending top must report backlog=1 (not 2)
        r_start1 = self.run_ho('start', repo)
        self.assertEqual(r_start1.returncode, 3)
        self.assertNotIn('WARN:BACKLOG>=2', r_start1.stdout)

        # Add a second distinct pending review and push it down too (tests 2nd push-down + backlog=2)
        r3 = self.run_ho(
            'log', repo, '--tool', 'Tester', '--write', '--review',
            '--done', '第二筆', '--verify', 'OK', '--next', '核對二',
            '--now', '2026-12-09 16:20',
        )
        self.assertEqual(r3.returncode, 0, r3.stdout + r3.stderr)
        r4 = self.run_ho(
            'log', repo, '--tool', 'Tester', '--stage', 'takeover', '--push-down', '--write',
            '--done', 'WIP2', '--verify', '未驗證', '--next', '繼續二',
            '--now', '2026-12-09 16:30',
        )
        self.assertEqual(r4.returncode, 0, r4.stdout + r4.stderr)
        txt2 = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        self.assertIn('- 阻塞點:\n  - 2020-01-01 00:00 需要審閱', txt2)
        self.assertIn('\n  - 2026-12-09 16:20 需要審閱', txt2)
        self.assertIn('\n- 已解除: 無\n\n## F. 交接日誌', txt2)
        self.assertNotIn('- 阻塞點:-', txt2)

        # Two distinct pushed-down pending reviews -> backlog>=2 warning fires
        r_start2 = self.run_ho('start', repo)
        self.assertEqual(r_start2.returncode, 3)
        self.assertIn('WARN:BACKLOG>=2', r_start2.stdout)
        self.assertEqual(list((SKILL / 'scripts').rglob('__pycache__')), [])

    def test_push_down_and_detect_edge_cases(self):
        sys.dont_write_bytecode = True
        scripts_dir = str(SKILL / 'scripts')
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        import _workflow_lib as wl

        top1 = (
            '### 2026-12-09 10:00 [build] Tester\n\n'
            '- 完成了什麼: a\n- 驗證方式: ok\n'
            '- 下一個 agent 該做什麼: 本次改動需要審閱：純文字檢查點\n'
            '- 地雷警告: 無'
        )
        # B1: empty blocker as A-section last field preserves blank line before ## B.
        doc_empty_last = (
            '# Memory\n\n## A. 目前狀態\n- 目前階段: build\n'
            '- 阻塞點: 無\n\n## B. 專案架構\n- ok\n\n'
            '## C. 交接日誌\n\n' + top1 + '\n'
        )
        out_empty, ch_empty = wl.push_down_pending_review(doc_empty_last, top1, '2026-12-09 10:00', 'LOCAL')
        self.assertTrue(ch_empty)
        self.assertIn('\n\n## B. 專案架構', out_empty)

        # B1: idempotency + pre-existing multiline blocker + A-section trailing blank line preserved
        doc = (
            '# Memory\n\n## A. 目前狀態\n- 目前階段: build\n'
            '- 阻塞點:\n  - 既有待處理\n\n## B. 專案架構\n- ok\n\n'
            '## C. 交接日誌\n\n' + top1 + '\n'
        )
        out1, ch1 = wl.push_down_pending_review(doc, top1, '2026-12-09 10:00', 'LOCAL')
        self.assertTrue(ch1)
        self.assertIn('- 阻塞點:\n  - 既有待處理\n  - 2026-12-09 10:00 需要審閱（LOCAL）：\n', out1)
        self.assertIn('\n\n## B. 專案架構', out1)
        self.assertNotIn('- 阻塞點:-', out1)

        # Same entry pushed down again -> idempotent (changed=False, byte-identical)
        out2, ch2 = wl.push_down_pending_review(out1, top1, '2026-12-09 10:00', 'LOCAL')
        self.assertFalse(ch2)
        self.assertEqual(out1, out2)

        # B2: top pending without <hash>..HEAD + same pushed-down entry -> backlog_count == 1
        info = wl.detect_pending_review(out1)
        self.assertTrue(info['has_unresolved'])
        self.assertEqual(info['backlog_count'], 1)
        self.assertEqual(list((SKILL / 'scripts').rglob('__pycache__')), [])


class WorkflowCheckTests(Sandbox):
    SCRIPT = SKILL / 'scripts' / 'workflow_check.py'

    def run_chk(self, *args):
        return command([sys.executable, self.SCRIPT, *args])

    def _make_dir(self, name='wf', llm_text=None, cmap_text='# Map\n\n## 0. 六十秒進入狀況\n- ok\n'):
        d = self.base / name
        d.mkdir(parents=True, exist_ok=True)
        (d / 'AGENTS.md').write_text('<!-- Playbook-Version: 21 -->\n<!-- Playbook-Variant: online -->\n# AGENTS\n', encoding='utf-8')
        if llm_text is None:
            llm_text = (
                '# Memory\n\n## A. 目前狀態\n- 目前階段: build\n- 阻塞點: 無\n\n'
                '## C. 交接日誌\n\n'
                '### 2026-12-09 16:00 [build] Tester\n\n'
                '- 完成了什麼: done\n- 驗證方式: ok\n'
                '- 下一個 agent 該做什麼: 無\n- 地雷警告: 無\n'
            )
        (d / 'LLM_MEMORY.md').write_text(llm_text, encoding='utf-8')
        if cmap_text is not None:
            (d / 'COMPONENT_MAP.md').write_text(cmap_text, encoding='utf-8')
        return d

    def test_clean_single_line_output_and_verbose(self):
        d = self._make_dir('clean1')
        r = self.run_chk(d)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(r.stdout.strip(), 'OK: 1 workflow dir(s) clean')
        rv = self.run_chk(d, '--verbose')
        self.assertEqual(rv.returncode, 0)
        self.assertIn('LLM=', rv.stdout)

    def test_first_entry_fail_old_entry_warn_and_multiline_field(self):
        # Valid multiline + fullwidth colon + bold + Agent uppercase on #1; bad #2 -> WARN only
        txt = (
            '# Memory\n\n## F. 交接日誌\n\n'
            '### 2026-12-09 16:10 [build] Tool\n\n'
            '- **完成了什麼**：\n  - item 1\n'
            '- 驗證方式：ok\n- 下一個 Agent 該做什麼: 無\n- 地雷警告: 無\n\n'
            '### 2026-12-09 15:00 bad header\n\n'
            '- 完成了什麼: old\n'
        )
        d = self._make_dir('fmt1', llm_text=txt)
        r = self.run_chk(d)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('[WARN] entry#2 BAD_HEADER', r.stdout)
        rs = self.run_chk(d, '--strict')
        self.assertEqual(rs.returncode, 1)

        # Bad #1 (placeholder <待填) -> FAIL
        txt_bad = txt.replace('item 1', '<待填：內容>')
        d2 = self._make_dir('fmt2', llm_text=txt_bad)
        r2 = self.run_chk(d2)
        self.assertEqual(r2.returncode, 1)
        self.assertIn('[FAIL] entry#1 BAD_FIELD(完成了什麼)', r2.stdout)

    def test_exact_size_boundaries_and_archive_index(self):
        d = self._make_dir('bound')
        # Exact 16384B COMPONENT_MAP -> PASS; 16385B -> FAIL
        head = '# Map\n\n## 0. 六十秒進入狀況\n'
        (d / 'COMPONENT_MAP.md').write_bytes(head.encode() + b'a' * (16384 - len(head.encode())))
        self.assertEqual(self.run_chk(d).returncode, 0)
        (d / 'COMPONENT_MAP.md').write_bytes(head.encode() + b'a' * (16385 - len(head.encode())))
        r = self.run_chk(d)
        self.assertEqual(r.returncode, 1)
        self.assertIn('COMPONENT_MAP.md=16385B(>16KB)', r.stdout)
        (d / 'COMPONENT_MAP.md').write_text(head, encoding='utf-8')

        # ARCHIVE > 16KB without index -> FAIL; with index -> PASS
        (d / 'ARCHIVE.md').write_bytes(b'# Arch\n' + b'x' * 17000)
        r_no_idx = self.run_chk(d)
        self.assertEqual(r_no_idx.returncode, 1)
        self.assertIn('NO_INDEX', r_no_idx.stdout)
        (d / 'ARCHIVE.md').write_bytes('# Arch\n\n## 0. 索引總表\n'.encode() + b'x' * 17000)
        self.assertEqual(self.run_chk(d).returncode, 0)

        # AGENTS.md > 16KB -> WARN only
        (d / 'AGENTS.md').write_bytes(b'# A\n' + b'z' * 17000)
        r_ag = self.run_chk(d)
        self.assertEqual(r_ag.returncode, 0)
        self.assertIn('[WARN] AGENTS.md=', r_ag.stdout)

    def test_entry_soft_limit_time_order_and_empty_log(self):
        # Entry > 1200B -> WARN
        big = '測' * 450  # 1350 UTF-8 bytes
        txt = (
            '# M\n\n## C. 交接日誌\n\n'
            f'### 2026-12-09 16:00 [build] Tool\n\n- 完成了什麼: {big}\n'
            '- 驗證方式: ok\n- 下一個 agent 該做什麼: 無\n- 地雷警告: 無\n'
        )
        d = self._make_dir('big', llm_text=txt)
        r = self.run_chk(d)
        self.assertEqual(r.returncode, 0)
        self.assertIn('ENTRY_SIZE=', r.stdout)

        # #1 < #2 time order -> FAIL
        txt_ord = (
            '# M\n\n## C. 交接日誌\n\n'
            '### 2026-12-09 15:00 [build] Tool\n\n- 完成了什麼: a\n- 驗證方式: ok\n- 下一個 agent 該做什麼: 無\n- 地雷警告: 無\n\n'
            '### 2026-12-09 16:00 [build] Tool\n\n- 完成了什麼: b\n- 驗證方式: ok\n- 下一個 agent 該做什麼: 無\n- 地雷警告: 無\n'
        )
        d2 = self._make_dir('ord', llm_text=txt_ord)
        r2 = self.run_chk(d2)
        self.assertEqual(r2.returncode, 1)
        self.assertIn('TIME_ORDER', r2.stdout)

        # 0 entries -> WARN (no crash); no workflow dirs -> exit 2
        d3 = self._make_dir('empty_log', llm_text='# M\n\n## C. 交接日誌\n')
        r3 = self.run_chk(d3)
        self.assertEqual(r3.returncode, 0)
        self.assertIn('NO_LOG_ENTRIES', r3.stdout)
        empty_dir = self.base / 'nowf'
        empty_dir.mkdir()
        self.assertEqual(self.run_chk(empty_dir).returncode, 2)


class RunTestsRunnerTests(Sandbox):
    RUNNER = ROOT / 'scripts' / 'run_tests.py'

    def _fake_repo(self, name='fake_repo', fail_skills=False):
        r = self.base / name
        (r / 'scripts').mkdir(parents=True)
        (r / 'tests').mkdir(parents=True)
        (r / 'Model_Council' / 'tests').mkdir(parents=True)
        (r / 'scripts' / 'sync_skills.sh').write_text(
            '#!/bin/sh\necho "[OK] a == b"\nexit 0\n', encoding='utf-8'
        )
        sk_body = (
            'import unittest\nclass T(unittest.TestCase):\n'
            f'    def test_one(self): self.assertTrue({not fail_skills})\n'
            'unittest.main()\n'
        )
        (r / 'tests' / 'test_skills.py').write_text(sk_body, encoding='utf-8')
        (r / 'Model_Council' / 'tests' / 'test_c.py').write_text(
            'import unittest\nclass C(unittest.TestCase):\n'
            '    def test_ok(self): self.assertEqual(1, 1)\n',
            encoding='utf-8',
        )
        (r / 'tests' / 'run_hook_tests.sh').write_text(
            '#!/bin/sh\necho "通過 3 項，失敗 0 項"\nexit 0\n', encoding='utf-8'
        )
        (r / 'tests' / 'run_e2e_playbook_tests.sh').write_text(
            '#!/bin/sh\necho "PASS: 2"\necho "FAIL: 0"\nexit 0\n', encoding='utf-8'
        )
        return r

    def test_all_pass_six_lines_and_no_pycache(self):
        fake = self._fake_repo('rt1')
        res = command([sys.executable, self.RUNNER, '--repo', fake])
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        lines = [ln for ln in res.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 6, res.stdout)
        self.assertIn('--- OK: 5 PASS, 0 FAIL, 0 SKIP', lines[-1])
        self.assertEqual(list(fake.rglob('__pycache__')), [])

    def test_failure_excerpt_only_unknown_and_no_sh_skip(self):
        fake = self._fake_repo('rt2', fail_skills=True)
        res = command([sys.executable, self.RUNNER, '--repo', fake, '--only', 'skills,council'])
        self.assertEqual(res.returncode, 1)
        self.assertIn('[FAIL] skills', res.stdout)
        self.assertIn('[PASS] council', res.stdout)
        self.assertIn('FAIL: test_one', res.stdout)

        bad = command([sys.executable, self.RUNNER, '--repo', fake, '--only', 'bogus'])
        self.assertEqual(bad.returncode, 2)

        # Simulate no POSIX sh -> SKIP returns 4; --allow-skip returns 0; FAIL overrides SKIP (1)
        env = os.environ.copy()
        env['RUN_TESTS_SH'] = ''
        r_skip = command([sys.executable, self.RUNNER, '--repo', fake, '--only', 'sync,council'], env=env)
        self.assertEqual(r_skip.returncode, 4, r_skip.stdout)
        self.assertIn('[SKIP] sync', r_skip.stdout)
        self.assertIn('INCOMPLETE', r_skip.stdout)

        r_allow = command(
            [sys.executable, self.RUNNER, '--repo', fake, '--only', 'sync,council', '--allow-skip'],
            env=env,
        )
        self.assertEqual(r_allow.returncode, 0, r_allow.stdout)

        r_fail = command([sys.executable, self.RUNNER, '--repo', fake, '--only', 'sync,skills'], env=env)
        self.assertEqual(r_fail.returncode, 1, r_fail.stdout)


class L1MigrationTests(Sandbox):
    """v21→v22 記憶遷移（修憲草案 r11 §3／§6-4）：未完成一律 HOLD 且版號不變。"""

    MEM = ('# Memory\n\n> - **Language and Encoding Standards**: x\n\n## A. 目前狀態\n'
           '- 目前階段: {stage}\n- 最後更新: 2020-01-01 00:00 / 當時階段: plan\n'
           '- 交接基準 commit: deadbee old\n- 進行中任務: 保留任務\n- 阻塞點: 無\n\n'
           '## B. 規劃\n\n### B2. 短期目標(本週)\n\n- [ ] 短期\n\n'
           '{goals}'
           '## C. 交接日誌\n\n### 2020-01-01 00:00 [plan] Fixture\n\n- 下一個 agent 該做什麼: 無\n')
    GOALS = '### B3. 中期目標(本月)\n\n- [ ] 中期甲\n\n### B4. 長期目標\n\n- [ ] 長期乙\n\n'

    def fixture(self, stage='plan', goals=None, archive=False, name='repo'):
        repo = self.repo(name)
        template, version, _ = upgrade.extract_online_template(SKILL)
        (repo / 'AGENTS.md').write_bytes(template.replace(
            f'Playbook-Version: {version}'.encode(), b'Playbook-Version: 21'))
        (repo / 'LLM_MEMORY.md').write_text(
            self.MEM.format(stage=stage, goals=self.GOALS if goals is None else goals), encoding='utf-8')
        (repo / 'COMPONENT_MAP.md').write_text(
            '# CM\n\n> - **Language and Encoding Standards**: x\n\n## 0. 六十秒進入狀況\n\n- 定位\n\n## 3. 地雷\n\n- 坑A\n',
            encoding='utf-8')
        if archive:
            (repo / 'ARCHIVE.md').write_text('# AR\n\n> - **Language and Encoding Standards**: x\n', encoding='utf-8')
        git(repo, 'add', '.')
        git(repo, 'commit', '-qm', 'fixture')
        return repo

    def run_up(self, repo, apply=True, finalize=False, confirm=None):  # confirm＝(item, result, basis, l2)
        template, version, lines = upgrade.extract_online_template(SKILL)
        item, result, basis, l2 = confirm or (None, None, '', '')
        args = argparse.Namespace(apply=apply, force_overwrite_custom=False, allow_bloat=False,
                                  tool='Test', reason='測試 v22', finalize=finalize,
                                  confirm_item=item, confirm_result=result, confirm_basis=basis,
                                  l2_files=l2)
        return upgrade.process_dir(repo, upgrade.find_git_root(repo), template, version, lines, args,
                                   '2030-01-01 12:00')

    def ver(self, repo):
        return upgrade.RE_VER.search((repo / 'AGENTS.md').read_text(encoding='utf-8')).group(1)

    def confirm_both(self, repo):
        self.assertEqual(self.run_up(repo, confirm=('2', '完成', '§3→〈專案環境〉', ''))[0], 'MIGRATING')
        self.assertEqual(self.run_up(repo, confirm=('4', '不適用', '已查 §3 坑A：專案綁定', ''))[0], 'MIGRATING')

    def test_needs_plan_stage(self):
        repo = self.fixture(stage='build')
        before = (repo / 'LLM_MEMORY.md').read_bytes()
        self.assertEqual(self.run_up(repo)[0], 'HOLD:NEED_PLAN')
        self.assertEqual((repo / 'LLM_MEMORY.md').read_bytes(), before)
        self.assertEqual(self.ver(repo), '21')

    def test_missing_or_duplicate_source_holds(self):
        for goals in ('### B3. 中期目標\n\n- a\n\n',
                      self.GOALS + '### 中期目標補充\n\n- b\n\n'):
            with self.subTest(goals=goals[:12]):
                self.tearDown(); self.setUp()
                repo = self.fixture(goals=goals)
                self.assertEqual(self.run_up(repo)[0], 'HOLD:L1_MIGRATE')
                self.assertEqual(self.ver(repo), '21')

    def test_dry_run_no_writes(self):
        repo = self.fixture()
        before = {n: (repo / n).read_bytes() for n in ('LLM_MEMORY.md', 'COMPONENT_MAP.md')}
        result = self.run_up(repo, apply=False)
        self.assertEqual(result[0], 'MIGRATING', result)
        for n, b in before.items():
            self.assertEqual((repo / n).read_bytes(), b)

    def test_migrate_idempotent_and_layers(self):
        repo = self.fixture()
        self.assertEqual(self.run_up(repo)[0], 'MIGRATING')
        llm = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        cmap = (repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8')
        self.assertNotIn('中期甲', llm)
        self.assertIn('層級: L3', llm)
        self.assertIn('短期', llm)
        self.assertEqual(cmap.count('中期甲'), 1)
        self.assertEqual(cmap.count('長期乙'), 1)
        self.assertIn('層級: L1+L2', cmap)
        self.assertIn('<!-- LOCKED:START -->', cmap)
        self.assertFalse((repo / 'ARCHIVE.md').exists())
        self.assertEqual(self.ver(repo), '21')
        self.assertEqual(self.run_up(repo)[0], 'MIGRATING')
        self.assertEqual((repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8'), cmap)

    def test_interrupted_source_not_removed_resumes(self):
        repo = self.fixture()
        self.run_up(repo)
        llm = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        (repo / 'LLM_MEMORY.md').write_text(llm.replace('## C. 交接日誌', self.GOALS + '## C. 交接日誌'),
                                            encoding='utf-8')
        self.assertEqual(self.run_up(repo)[0], 'MIGRATING')
        self.assertNotIn('中期甲', (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8'))
        self.assertEqual((repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8').count('中期甲'), 1)

    def test_no_record_and_source_gone_holds(self):
        repo = self.fixture()
        self.run_up(repo)
        mig.record_path(repo, repo).unlink()
        self.assertEqual(self.run_up(repo)[0], 'HOLD:L1_MIGRATE')

    def test_destination_missing_holds(self):
        repo = self.fixture()
        self.run_up(repo)
        cmap = (repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8')
        (repo / 'COMPONENT_MAP.md').write_text(cmap.replace('- [ ] 中期甲\n', ''), encoding='utf-8')
        self.assertEqual(self.run_up(repo)[0], 'HOLD:L1_MIGRATE')
        self.assertEqual(self.ver(repo), '21')

    def test_finalize_requires_confirmations(self):
        repo = self.fixture()
        self.run_up(repo)
        self.assertEqual(self.run_up(repo, finalize=True)[0], 'HOLD:L1_MIGRATE')
        self.assertEqual(self.run_up(repo, confirm=('2', '完成', '', ''))[0], 'HOLD:L1_MIGRATE')
        self.run_up(repo, confirm=('2', '完成', '§3→L2', ''))
        self.assertEqual(self.run_up(repo, finalize=True)[0], 'HOLD:L1_MIGRATE')
        self.assertEqual(self.ver(repo), '21')

    def test_stale_confirmation_holds(self):
        repo = self.fixture()
        self.run_up(repo)
        self.confirm_both(repo)
        with (repo / 'COMPONENT_MAP.md').open('a', encoding='utf-8') as f:
            f.write('- 後改\n')
        self.assertEqual(self.run_up(repo, finalize=True)[0], 'HOLD:L1_MIGRATE')
        self.assertEqual(self.ver(repo), '21')

    # --- 2026-12-18 Codex 審 Fail 修正回歸（①等值目標、合併標題、②預覽偷寫／壞紀錄／寫入順序／證據）---

    def _finish(self, repo):
        self.confirm_both(repo)
        return self.run_up(repo, finalize=True)

    def test_equal_placeholder_goals_treated_empty(self):
        for ph in ('- [ ] 無', '（目前無）', '- （目前無）'):
            with self.subTest(ph=ph):
                self.tearDown(); self.setUp()
                repo = self.fixture(goals=f'### D. 中期目標\n\n{ph}\n\n### E. 長期目標\n\n{ph}\n\n')
                result = self.run_up(repo)
                self.assertEqual(result[0], 'MIGRATING', result)
                self.assertIn('mid:empty_removed', result[2])
                self.assertIn('long:empty_removed', result[2])
                llm = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
                self.assertNotIn('中期目標', llm.split('<!-- 中／長期')[0])
                self.assertEqual(self._finish(repo)[0], 'UPGRADED')

    def test_equal_real_goals_each_moved_under_own_heading(self):
        repo = self.fixture(goals='### D. 中期目標\n\n- [ ] 同一件事\n\n### E. 長期目標\n\n- [ ] 同一件事\n\n')
        result = self.run_up(repo)
        self.assertIn('mid:moved', result[2])
        self.assertIn('long:moved', result[2])
        cmap = (repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8')
        self.assertEqual(cmap.count('同一件事'), 2)
        for title in ('長期目標', '中期目標'):
            self.assertEqual(mig._dst_count(cmap, '- [ ] 同一件事', title), 1)
        self.assertEqual(self.run_up(repo)[0], 'MIGRATING')  # 重跑冪等
        self.assertEqual((repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8').count('同一件事'), 2)
        self.assertEqual(self._finish(repo)[0], 'UPGRADED')

    def test_finalize_holds_when_one_equal_goal_lost(self):
        repo = self.fixture(goals='### D. 中期目標\n\n- [ ] 同一件事\n\n### E. 長期目標\n\n- [ ] 同一件事\n\n')
        self.run_up(repo)
        cmap = (repo / 'COMPONENT_MAP.md').read_text(encoding='utf-8')
        mid_at = cmap.index('### 中期目標')
        cmap = cmap[:mid_at] + cmap[mid_at:].replace('- [ ] 同一件事\n', '', 1)
        (repo / 'COMPONENT_MAP.md').write_text(cmap, encoding='utf-8')
        self.assertEqual(self.run_up(repo)[0], 'HOLD:L1_MIGRATE')  # 來源已移除且 L1 中期段無 → 停
        self.assertEqual(self.ver(repo), '21')

    def test_merged_goal_heading_holds(self):
        for goals in ('### C. 短／中／長期目標\n\n- [ ] 短甲\n\n### 中期目標\n\n- [ ] 中乙\n\n',
                      '### 中期目標\n\n- a\n\n### 中長期目標\n\n- b\n\n'):
            with self.subTest(goals=goals[:14]):
                self.tearDown(); self.setUp()
                repo = self.fixture(goals=goals)
                before = (repo / 'LLM_MEMORY.md').read_bytes()
                result = self.run_up(repo)
                self.assertEqual(result[0], 'HOLD:L1_MIGRATE', result)
                self.assertIn('merges goal terms', result[2])
                self.assertEqual((repo / 'LLM_MEMORY.md').read_bytes(), before)
                self.assertFalse(mig.record_path(repo, repo).exists())
        self.assertFalse(mig.merged_heading('### B4. 長期目標'))
        self.assertFalse(mig.merged_heading('### B3. 中期目標(本月)'))
        self.assertTrue(mig.merged_heading('## C. 短／中／長期目標'))

    def test_confirm_without_apply_does_not_write_record(self):
        repo = self.fixture()
        self.run_up(repo)
        rp = mig.record_path(repo, repo)
        before = rp.read_bytes()
        result = self.run_up(repo, apply=False, confirm=('2', '完成', '§3→L2', ''))
        self.assertEqual(result[0], 'MIGRATING', result)
        self.assertIn('[dry-run]', result[2])
        self.assertEqual(rp.read_bytes(), before)
        self.assertIsNone(mig.load_record(rp)['confirm']['2'])

    def test_corrupt_record_holds_not_crash(self):
        for bad in ('[]', '{not json', '{"from": 21, "to": 22}', '"x"'):
            with self.subTest(bad=bad):
                self.tearDown(); self.setUp()
                repo = self.fixture()
                self.run_up(repo)
                rp = mig.record_path(repo, repo)
                rp.write_text(bad, encoding='utf-8')
                for kw in ({}, {'finalize': True}, {'confirm': ('2', '完成', 'x', '')}):
                    result = self.run_up(repo, **kw)
                    self.assertEqual(result[0], 'HOLD:L1_MIGRATE', (kw, result))
                    self.assertIn('record', result[2])
                self.assertEqual(rp.read_text(encoding='utf-8'), bad)  # 不覆寫壞紀錄
                self.assertEqual(self.ver(repo), '21')

    def test_log_write_failure_keeps_version(self):
        repo = self.fixture()
        self.run_up(repo)
        self.confirm_both(repo)
        llm_before = (repo / 'LLM_MEMORY.md').read_bytes()
        real = upgrade._atomic_write

        def fail_on(name):
            def fake(path, data):
                if path.name == name:
                    raise OSError('disk full')
                return real(path, data)
            return fake

        orig = upgrade._atomic_write
        try:
            upgrade._atomic_write = fail_on('LLM_MEMORY.md')
            result = self.run_up(repo, finalize=True)
            self.assertEqual(result[0], 'HOLD:WRITE_ERR', result)
            self.assertEqual(self.ver(repo), '21')
            self.assertEqual((repo / 'LLM_MEMORY.md').read_bytes(), llm_before)
            upgrade._atomic_write = fail_on('AGENTS.md')
            result = self.run_up(repo, finalize=True)
            self.assertEqual(result[0], 'HOLD:WRITE_ERR', result)
            self.assertIn('rolled back', result[2])
            self.assertEqual(self.ver(repo), '21')
            self.assertEqual((repo / 'LLM_MEMORY.md').read_bytes(), llm_before)
        finally:
            upgrade._atomic_write = orig
        self.assertTrue(mig.record_path(repo, repo).exists())  # 紀錄保留可重跑
        self.assertEqual(self.run_up(repo, finalize=True)[0], 'UPGRADED')
        self.assertEqual(list(repo.glob('.*upgrade-tmp')), [])

    def test_finalize_lists_migration_files_and_evidence(self):
        repo = self.fixture(archive=True)
        (repo / 'docs').mkdir()
        (repo / 'docs' / 'l2.md').write_text('# L2\n', encoding='utf-8')
        self.run_up(repo)
        self.run_up(repo, confirm=('2', '完成', '§3 坑A→〈專案環境〉', 'docs/l2.md'))
        self.run_up(repo, confirm=('4', '不適用', '已查 §3：專案綁定', ''))
        dry = self.run_up(repo, apply=False, finalize=True)
        self.assertEqual(dry[0], 'DRY-RUN', dry)
        result = self.run_up(repo, finalize=True)
        self.assertEqual(result[0], 'UPGRADED', result)
        for f in ('AGENTS.md', 'LLM_MEMORY.md', 'COMPONENT_MAP.md', 'ARCHIVE.md', 'docs/l2.md'):
            self.assertIn(f, result[3])
        self.assertIn('②完成（§3 坑A→〈專案環境〉）', result[2])
        self.assertIn('④不適用（已查 §3：專案綁定）', result[2])
        llm = (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8')
        self.assertIn('②完成（§3 坑A→〈專案環境〉）', llm)

    def test_full_flow_upgrades_and_cleans_record(self):
        repo = self.fixture(archive=True)
        self.run_up(repo)
        self.assertIn('層級: L4', (repo / 'ARCHIVE.md').read_text(encoding='utf-8'))
        self.confirm_both(repo)
        result = self.run_up(repo, finalize=True)
        self.assertEqual(result[0], 'UPGRADED', result)
        self.assertEqual((repo / 'AGENTS.md').read_bytes(), upgrade.extract_online_template(SKILL)[0])
        self.assertFalse(mig.record_path(repo, repo).exists())
        self.assertIn('需要審閱', (repo / 'LLM_MEMORY.md').read_text(encoding='utf-8'))

    def test_confirm_item_rejects_workspace_and_does_not_recurse_nested(self):
        # 1. workspace 多倉目標：--confirm-item 必拒（rc=2）且兩倉紀錄皆未被寫入
        ws = self.base / 'ws'
        r1 = self.fixture(name='ws/r1')
        r2 = self.fixture(name='ws/r2')
        # 先在 r1 內建未遷移之巢狀子工作流（複製尚未遷移之 r2 檔案）
        nested = r1 / 'sub'
        nested.mkdir()
        for f in ('AGENTS.md', 'LLM_MEMORY.md', 'COMPONENT_MAP.md'):
            shutil.copy2(r2 / f, nested / f)
        git(r1, 'add', 'sub')
        git(r1, 'commit', '-qm', '[plan] add nested workflow')

        self.assertEqual(self.run_up(r1)[0], 'MIGRATING')
        self.assertEqual(self.run_up(r2)[0], 'MIGRATING')
        self.assertEqual(self.run_up(nested)[0], 'MIGRATING')
        res = command([
            sys.executable, SKILL / 'scripts/workflow_upgrade.py', ws,
            '--confirm-item', '2', '--confirm-result', '完成',
            '--confirm-basis', '§3→L2', '--apply',
        ])
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertIn('--confirm-item requires a single workflow directory', res.stderr)
        self.assertIsNone(mig.load_record(mig.record_path(r1, r1))['confirm']['2'])
        self.assertIsNone(mig.load_record(mig.record_path(r2, r2))['confirm']['2'])

        # 2. 單倉含巢狀子工作流：對根 dir --confirm-item 僅寫根紀錄，不動子工作流紀錄
        res2 = command([
            sys.executable, SKILL / 'scripts/workflow_upgrade.py', r1,
            '--confirm-item', '2', '--confirm-result', '完成',
            '--confirm-basis', '根§3→L2', '--apply',
        ])
        self.assertEqual(res2.returncode, 3, res2.stdout + res2.stderr)  # MIGRATING -> rc 3
        self.assertIsNotNone(mig.load_record(mig.record_path(r1, r1))['confirm']['2'])
        self.assertIsNone(mig.load_record(mig.record_path(r1, nested))['confirm']['2'])


class LayerAuditTests(Sandbox):
    """§6-3：v22 層級標記與〈本專案例外條款〉稽核（WARN）。"""

    def wf(self, clauses, ver=22, layers=True):
        d = self.base / f'w{abs(hash((tuple(clauses), ver, layers))) % 100000}'
        d.mkdir()
        (d / 'AGENTS.md').write_text(f'<!-- Playbook-Version: {ver} -->\n<!-- Playbook-Variant: online -->\n',
                                     encoding='utf-8')
        lay = '層級: L1+L2\n' if layers else ''
        body = '\n'.join(clauses) or '- （無）'
        (d / 'COMPONENT_MAP.md').write_text(
            f'# CM\n{lay}\n## 0. 六十秒進入狀況\n\n## 1. 專案根本法\n\n<!-- LOCKED:START -->\n'
            f'### 1.6 本專案例外條款\n\n{body}\n<!-- LOCKED:END -->\n', encoding='utf-8')
        (d / 'LLM_MEMORY.md').write_text('# M\n層級: L3\n', encoding='utf-8')
        return [m for _, m in check.check_layers(d)]

    def test_pre_v22_skipped(self):
        self.assertEqual(self.wf(['- 亂寫'], ver=21, layers=False), [])

    def test_missing_layer_and_bad_format(self):
        msgs = self.wf(['- 亂寫'], layers=False)
        self.assertTrue(any('NO_LAYER_MARK in COMPONENT_MAP.md' in m for m in msgs), msgs)
        self.assertTrue(any('EXCEPTION_FORMAT' in m for m in msgs), msgs)

    def test_valid_clauses_clean(self):
        msgs = self.wf([
            '- 常設免審｜範圍: notes/**/*.md｜依據: Supremacy (3)｜user 2026-12-17 裁「筆記免審」',
            '- 常設免審（提案籃）｜範圍: 修憲提案.md｜依據: Supremacy (3)｜user 2026-11-25 裁「免審」',
            '- 日誌門檻 2x｜範圍: LLM_MEMORY.md｜依據: Supremacy (1)｜user 2026-12-17 裁「放寬」',
        ])
        self.assertEqual(msgs, [])

    def test_never_exempt_and_basket_rules(self):
        cases = {
            'scripts/run.py': 'EXEMPT_NEVER_SCOPE', 'docs/a.md': 'EXEMPT_NEVER_SCOPE',
            '**/*.md': 'EXEMPT_NEVER_SCOPE', 'COMPONENT_MAP.md': 'EXEMPT_NEVER_SCOPE',
            'ideas/提案.md': 'BASKET_UNTYPED',
        }
        for scope, want in cases.items():
            with self.subTest(scope=scope):
                msgs = self.wf([f'- 常設免審｜範圍: {scope}｜依據: Supremacy (3)｜user 2026-12-17 裁「x」'])
                self.assertTrue(any(want in m for m in msgs), msgs)
        for scope in ('ideas/*.md', 'proposals/x.md', 'my-plan.md', '設計.md'):
            with self.subTest(basket=scope):
                msgs = self.wf([f'- 常設免審（提案籃）｜範圍: {scope}｜依據: Supremacy (3)｜user 2026-12-17 裁「x」'])
                self.assertTrue(any('BASKET_SCOPE' in m for m in msgs), msgs)
        self.assertEqual(self.wf(['- 常設免審（提案籃）｜範圍: explanation.md｜依據: Supremacy (3)｜user 2026-12-17 裁「x」']), [])

    def test_basket_obeys_never_exempt_list(self):
        for scope in ('COMPONENT_MAP.md', 'src/提案.md', 'AGENTS.md'):
            with self.subTest(scope=scope):
                msgs = self.wf([f'- 常設免審（提案籃）｜範圍: {scope}｜依據: Supremacy (3)｜user 2026-12-17 裁「x」'])
                self.assertTrue(any('BASKET_NEVER_SCOPE' in m for m in msgs), msgs)
        msgs = self.wf(['- 常設免審（提案籃）｜範圍: a.md、b.md｜依據: Supremacy (3)｜user 2026-12-17 裁「x」'])
        self.assertTrue(any('BASKET_SCOPE' in m for m in msgs), msgs)

    def test_empty_scope_warns(self):
        for kind, n in (('常設免審', '3'), ('常設免審（提案籃）', '3'), ('日誌門檻 2x', '1')):
            with self.subTest(kind=kind):
                msgs = self.wf([f'- {kind}｜範圍: ｜依據: Supremacy ({n})｜user 2026-12-17 裁「x」'])
                self.assertTrue(any('EXCEPTION_EMPTY_SCOPE' in m for m in msgs), msgs)

    def test_sensitive_glob_expanded(self):
        for scope in ('AGENTS*.md', '*MAP.md', '**/*.MD', '*/*', '[Aa]GENTS.md', '*.md', '*/AGENTS.md',
                      'notes/x.md、AGENTS.md', 'agents.md'):
            with self.subTest(scope=scope):
                msgs = self.wf([f'- 常設免審｜範圍: {scope}｜依據: Supremacy (3)｜user 2026-12-17 裁「x」'])
                self.assertTrue(any('EXEMPT_NEVER_SCOPE' in m for m in msgs), msgs)
        for scope in ('notes/*.md', 'notes/**/*.md', 'LLM_MEMORY.md', 'journal/2026-*.md'):
            with self.subTest(clean=scope):
                self.assertEqual(self.wf([f'- 常設免審｜範圍: {scope}｜依據: Supremacy (3)｜user 2026-12-17 裁「x」']), [])

    def test_threshold_over_2x(self):
        msgs = self.wf(['- 日誌門檻 3x｜範圍: LLM_MEMORY.md｜依據: Supremacy (1)｜user 2026-12-17 裁「放寬」'])
        self.assertTrue(any('OVER_2X' in m for m in msgs), msgs)

    def test_shell_scripts_brace_vars_before_non_ascii(self):
        """macOS /bin/sh (Bash 3.2) red line: $VAR directly before non-ASCII (e.g. 全形標點) fails or expands empty."""
        import re
        bad = []
        pat = re.compile(r'\$[A-Za-z_][A-Za-z0-9_]*[^\x00-\x7f]')
        targets = sorted(
            list((ROOT / 'scripts').glob('*.sh'))
            + [p for p in (ROOT / 'scripts' / 'hooks').iterdir() if p.is_file()]
            + list((ROOT / 'skills').glob('*/scripts/*.sh'))
            + list((ROOT / 'tests').glob('*.sh'))
        )
        self.assertTrue(any(p.parent == ROOT / 'scripts' / 'hooks' for p in targets))
        self.assertTrue(any('skills' in p.parts for p in targets))
        for p in targets:
            heredoc_end = None
            for lineno, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
                if heredoc_end is not None:
                    if line.strip() == heredoc_end:
                        heredoc_end = None
                    continue
                if line.lstrip().startswith('#'):
                    continue
                for m in pat.finditer(line):
                    bad.append(f'{p.relative_to(ROOT)}:{lineno}: {m.group(0)}')
                hm = re.search(r"<<-?\s*'([A-Za-z_][A-Za-z0-9_]*)'", line)
                if hm:
                    heredoc_end = hm.group(1)
        self.assertEqual(bad, [], f'Use ${{VAR}} before non-ASCII for macOS Bash 3.2: {bad}')


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    unittest.main()
