#!/usr/bin/env python3
"""
Focused regression tests for the skills tooling:

    scripts/validate-frontmatter.py
    scripts/update-category-index.py
    scripts/check-sync.py

Uses only the Python standard library (unittest) and runs each script as a
subprocess against a throwaway repository root, so the real repository is never
touched.

Run with:
    python scripts/test_skills_tooling.py
    python -m unittest discover -s scripts -p "test_*.py"
"""

import json
import subprocess  # nosec B404 - test harness runs this repository's own scripts only
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
VALIDATOR = SCRIPTS / 'validate-frontmatter.py'
INDEXER = SCRIPTS / 'update-category-index.py'
SYNC = SCRIPTS / 'check-sync.py'

VALID_FRONTMATTER = """---
name: {name}
description: Use when testing the skills tooling.
version: 1.0.0
author: DracieVajko
authorship: original
category: core
---

# {name}
"""


class RepoFixture:
    """Build a minimal but structurally valid repository in a temp directory."""

    def __init__(self, base):
        self.root = Path(base)
        (self.root / 'skills' / 'original').mkdir(parents=True, exist_ok=True)
        (self.root / 'catalog' / 'links').mkdir(parents=True, exist_ok=True)
        (self.root / 'docs').mkdir(parents=True, exist_ok=True)
        self.write_link_files()

    def write_skill(self, rel_dir, text=None, name=None):
        directory = self.root / rel_dir
        directory.mkdir(parents=True, exist_ok=True)
        if text is None:
            text = VALID_FRONTMATTER.format(name=name or directory.name)
        (directory / 'SKILL.md').write_text(text, encoding='utf-8', newline='\n')
        return directory

    def write_link_files(self, skill_links=(), pinned_links=()):
        links = self.root / 'catalog' / 'links'
        (links / 'skill-links.txt').write_text(
            '\n'.join(skill_links) + ('\n' if skill_links else ''),
            encoding='utf-8', newline='\n')
        (links / 'pinned-links.txt').write_text(
            '\n'.join(pinned_links) + ('\n' if pinned_links else ''),
            encoding='utf-8', newline='\n')

    def write_items(self, items):
        catalog = self.root / 'catalog'
        catalog.mkdir(parents=True, exist_ok=True)
        (catalog / 'items.json').write_text(
            json.dumps(items, ensure_ascii=False, indent=4) + '\n',
            encoding='utf-8', newline='\n')


def run(script, root, *args):
    return subprocess.run(  # nosec B603 - fixed interpreter and script paths, no shell
        [sys.executable, str(script), '--root', str(root), *args],
        capture_output=True, text=True, encoding='utf-8', cwd=str(root),
        timeout=120,
    )


class BaseTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = RepoFixture(self._tmp.name)


class ValidatorDiscoveryTests(BaseTest):
    def test_discovers_original_root(self):
        self.repo.write_skill('skills/original/original-a')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Validated 1 skills', result.stdout)

    def test_empty_root_is_valid(self):
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Validated 0 skills', result.stdout)

    def test_missing_required_root_fails(self):
        import shutil
        shutil.rmtree(self.repo.root / 'skills/original')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing required skill root 'skills/original/'", result.stdout)

    def test_excluded_backup_content_is_ignored(self):
        self.repo.write_skill('skills/original/original-a')
        self.repo.write_skill('skills/original/_backups/agent-harnesses/ghost')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Validated 1 skills', result.stdout)
        self.assertNotIn('ghost', result.stdout)

    def test_repo_directory_name_is_not_excluded(self):
        """Exclusions are exact directory names, not broad repository globs."""
        self.repo.write_skill('skills/original/example-collection/kept')
        self.repo.write_skill('skills/original/example-something-else')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Validated 2 skills', result.stdout)

    def test_exclusion_is_exact_name_not_prefix(self):
        """A skill folder named like an excluded sibling must still be found."""
        self.repo.write_skill('skills/original/_backups-extra')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Validated 1 skills', result.stdout)

    def test_excluded_skill_folder_is_skipped(self):
        """An exact excluded directory name is skipped at any depth below a root."""
        self.repo.write_skill('skills/original/keep')
        self.repo.write_skill('skills/original/_private-review')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Validated 1 skills', result.stdout)


class ValidatorFrontmatterTests(BaseTest):
    def test_valid_frontmatter_passes(self):
        self.repo.write_skill('skills/original/original-a')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('0 errors', result.stdout)

    def test_invalid_frontmatter_fails(self):
        self.repo.write_skill(
            'skills/original/broken',
            text="---\nname: broken\nversion: 1.0.0\n---\n\n# broken\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing required field 'description'", result.stdout)

    def test_missing_frontmatter_fails(self):
        self.repo.write_skill('skills/original/plain', text='# no frontmatter\n')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn('No YAML frontmatter', result.stdout)

    def test_name_folder_mismatch_fails(self):
        self.repo.write_skill('skills/original/folder-name', name='other-name')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn('does not match folder', result.stdout)

    def test_optional_metadata_is_warning_not_error(self):
        self.repo.write_skill(
            'skills/original/minimal',
            text="---\nname: minimal\ndescription: Use when testing.\n"
                 "author: DracieVajko\nauthorship: original\n---\n\n# minimal\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("Optional field 'version' not set", result.stdout)


class ValidatorAuthorshipTests(BaseTest):
    """skills/original/ is only for the owner's own work; never relabel others'."""

    def test_third_party_author_in_original_root_fails(self):
        self.repo.write_skill(
            'skills/original/borrowed',
            text="---\nname: borrowed\ndescription: Use when testing.\n"
                 "author: SomeoneElse\nauthorship: third-party\n---\n\n# x\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("skills/original/ is for the owner's own work", result.stdout)

    def test_missing_authorship_in_original_root_fails(self):
        self.repo.write_skill(
            'skills/original/unlabelled',
            text="---\nname: unlabelled\ndescription: Use when testing.\n"
                 "author: DracieVajko\n---\n\n# x\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("expected authorship: original", result.stdout)

    def test_owner_author_in_third_party_root_fails(self):
        self.repo.write_skill(
            'skills/third-party/own-copy',
            text="---\nname: own-copy\ndescription: Use when testing.\n"
                 "author: DracieVajko\nauthorship: original\n---\n\n# x\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn('inside skills/third-party/', result.stdout)

    def test_upstream_third_party_skill_is_allowed(self):
        self.repo.write_skill('skills/original/original-a')
        self.repo.write_skill(
            'skills/third-party/upstream',
            text="---\nname: upstream\ndescription: Use when testing.\n"
                 "license: MIT\n---\n\n# x\n")
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 0, result.stdout)


class ValidatorCollisionTests(BaseTest):
    def test_same_scope_collision_is_error(self):
        self.repo.write_skill('skills/original/dup-one', name='dup')
        self.repo.write_skill('skills/original/dup-two', name='dup')
        result = run(VALIDATOR, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Duplicate skill name 'dup' in scope 'skills/original'",
                      result.stdout)


class IndexerTests(BaseTest):
    def setUp(self):
        super().setUp()
        self.repo.write_skill('skills/original/original-a')
        self.repo.write_link_files(
            skill_links=('https://raw.githubusercontent.com/example/example/main/skills/link-one/SKILL.md',),
            pinned_links=(
                'https://raw.githubusercontent.com/example/example-pinned/release/v1/skills/link-two/SKILL.md',),
        )
        self.index_path = self.repo.root / 'docs' / 'CATEGORY_INDEX.md'

    def test_generation_is_deterministic(self):
        first = run(INDEXER, self.repo.root)
        self.assertEqual(first.returncode, 0, first.stderr)
        content_a = self.index_path.read_text(encoding='utf-8')
        second = run(INDEXER, self.repo.root)
        self.assertEqual(second.returncode, 0, second.stderr)
        content_b = self.index_path.read_text(encoding='utf-8')
        self.assertEqual(content_a, content_b)

    def test_check_reports_stale_then_fresh(self):
        stale = run(INDEXER, self.repo.root, '--check')
        self.assertEqual(stale.returncode, 1)
        self.assertIn('STALE', stale.stdout)

        run(INDEXER, self.repo.root)
        fresh = run(INDEXER, self.repo.root, '--check')
        self.assertEqual(fresh.returncode, 0, fresh.stdout)
        self.assertIn('up to date', fresh.stdout)

    def test_check_does_not_rewrite(self):
        run(INDEXER, self.repo.root)
        before = self.index_path.read_text(encoding='utf-8')
        self.index_path.write_text(before + '\n<!-- hand edit -->\n', encoding='utf-8')
        edited = self.index_path.read_text(encoding='utf-8')
        run(INDEXER, self.repo.root, '--check')
        self.assertEqual(self.index_path.read_text(encoding='utf-8'), edited)

    def test_external_links_are_urls_not_missing_files(self):
        run(INDEXER, self.repo.root)
        content = self.index_path.read_text(encoding='utf-8')
        self.assertIn('External Skills (Links Only)', content)
        self.assertIn('### example/example (1)', content)
        self.assertIn('[`link-one`](https://raw.githubusercontent.com/example/example/main/skills/link-one/SKILL.md)', content)
        self.assertIn('### example/example-pinned (1)', content)
        self.assertNotIn('Category directory not found', content)

    def test_external_descriptions_render_when_catalog_has_them(self):
        url = 'https://raw.githubusercontent.com/example/example/main/skills/link-one/SKILL.md'
        self.repo.write_items([
            {
                'authorship': 'link-only',
                'name': 'link-one',
                'raw_url': url,
                'description': 'Curated description for the link.',
            }
        ])
        run(INDEXER, self.repo.root)
        content = self.index_path.read_text(encoding='utf-8')
        self.assertIn('Curated description for the link.', content)

    def test_local_links_are_relative_to_docs(self):
        run(INDEXER, self.repo.root)
        content = self.index_path.read_text(encoding='utf-8')
        self.assertIn('(../skills/original/original-a/SKILL.md)', content)

    def test_no_removed_local_sections(self):
        run(INDEXER, self.repo.root)
        content = self.index_path.read_text(encoding='utf-8')
        self.assertNotIn('Modified local skills', content)
        self.assertNotIn('Third-party local skills', content)


class IndexerAuthorityTests(BaseTest):
    """Authoritative link files must fail loudly, never silently empty."""

    def setUp(self):
        super().setUp()
        self.repo.write_link_files(
            ['https://raw.githubusercontent.com/owner/repo/main/skills/alpha/SKILL.md'])

    def test_missing_authoritative_link_file_fails(self):
        (self.repo.root / 'catalog' / 'links' / 'pinned-links.txt').unlink()
        result = run(INDEXER, self.repo.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn('Missing authoritative link file', result.stdout)

    def test_check_does_not_write_on_success(self):
        run(INDEXER, self.repo.root)
        index_path = self.repo.root / 'docs' / 'CATEGORY_INDEX.md'
        before = index_path.read_bytes()
        mtime_before = index_path.stat().st_mtime_ns
        result = run(INDEXER, self.repo.root, '--check')
        self.assertEqual(result.returncode, 0)
        self.assertEqual(index_path.read_bytes(), before)
        self.assertEqual(index_path.stat().st_mtime_ns, mtime_before)


# Third-party skills bundled under skills/third-party/ with an upstream license
# and a provenance entry. Keep this list in sync with
# skills/third-party/PROVENANCE.md and docs/THIRD-PARTY-LICENSES.md.
APPROVED_THIRD_PARTY_SKILLS = [
    'accessibility-compliance/SKILL.md',
    'accessibility-engineering/SKILL.md',
    'accessibility-testing/SKILL.md',
    'adaptive/SKILL.md',
    'agent-reach/SKILL.md',
    'agp-9-upgrade/SKILL.md',
    'android-automation-testing-frameworks/SKILL.md',
    'android-cli/SKILL.md',
    'android-compose/SKILL.md',
    'android-for-cars-parked-apps/SKILL.md',
    'android-intent-security/SKILL.md',
    'android-jni-security/SKILL.md',
    'android-permissions-security/SKILL.md',
    'android-profiler/SKILL.md',
    'animate/SKILL.md',
    'animation-performance/SKILL.md',
    'animation-vocabulary/SKILL.md',
    'anr-audit-and-fix/SKILL.md',
    'api-and-interface-design/SKILL.md',
    'appfunctions/SKILL.md',
    'apple-design/SKILL.md',
    'ask-ux/SKILL.md',
    'better-accessibility/SKILL.md',
    'better-colors/SKILL.md',
    'better-interface/SKILL.md',
    'better-layout/SKILL.md',
    'better-motion/SKILL.md',
    'better-typography/SKILL.md',
    'better-ui/SKILL.md',
    'better-writing/SKILL.md',
    'blind-llm-agents/SKILL.md',
    'brand/SKILL.md',
    'break/SKILL.md',
    'browser-testing-with-devtools/SKILL.md',
    'build-design/SKILL.md',
    'camerax/SKILL.md',
    'choreograph/SKILL.md',
    'ci-cd-and-automation/SKILL.md',
    'ci-cd-ui-test-integration/SKILL.md',
    'code-review-and-quality/SKILL.md',
    'code-simplification/SKILL.md',
    'compose-animations/SKILL.md',
    'compose-component-design/SKILL.md',
    'compose-focus-navigation/SKILL.md',
    'compose-performance/SKILL.md',
    'compose-state-and-effects/SKILL.md',
    'compose-ui-testing-patterns/SKILL.md',
    'constraint-driven-development/SKILL.md',
    'context-engineering/SKILL.md',
    'credential-holder/SKILL.md',
    'credential-issuer/SKILL.md',
    'credential-verifier/SKILL.md',
    'cross-platform-ui-testing-strategy/SKILL.md',
    'debugging-and-error-recovery/SKILL.md',
    'deprecation-and-migration/SKILL.md',
    'design-system-patterns/SKILL.md',
    'design/SKILL.md',
    'display-glasses-with-jetpack-compose-glimmer/SKILL.md',
    'documentation-and-adrs/SKILL.md',
    'doubt-driven-development/SKILL.md',
    'edge-to-edge/SKILL.md',
    'egm-bootstrap/SKILL.md',
    'egm-brainstorm/SKILL.md',
    'egm-draft/SKILL.md',
    'egm-drift-report/SKILL.md',
    'egm-lite/SKILL.md',
    'egm-resolve/SKILL.md',
    'egm-review-loop/SKILL.md',
    'egm-review/SKILL.md',
    'egm/SKILL.md',
    'emil-design-eng/SKILL.md',
    'engage-sdk-integration/SKILL.md',
    'explain-interface/SKILL.md',
    'fix-layout-shift/SKILL.md',
    'frontend-ui-engineering/SKILL.md',
    'gestures/SKILL.md',
    'git-workflow-and-versioning/SKILL.md',
    'glance-appwidget-updates-and-memory/SKILL.md',
    'glance-canonical-layouts/SKILL.md',
    'graphify/SKILL.md',
    'idea-refine/SKILL.md',
    'improve-animations/SKILL.md',
    'incremental-implementation/SKILL.md',
    'ink-app-builder/SKILL.md',
    'ink-custom-brush-builder/SKILL.md',
    'interaction-design/SKILL.md',
    'interface-review/SKILL.md',
    'interview-me/SKILL.md',
    'ios-to-android/SKILL.md',
    'jetpack-compose-performance/SKILL.md',
    'leanback-to-compose-tv-migration/SKILL.md',
    'litert-lm/SKILL.md',
    'litert-runtime/SKILL.md',
    'media3-cast-integration/SKILL.md',
    'migrate-xml-views-to-jetpack-compose/SKILL.md',
    'ml-kit-genai-prompt-api/SKILL.md',
    'mlkit-agent-api/SKILL.md',
    'mobile-android-design/SKILL.md',
    'mobile-app-ui-design/SKILL.md',
    'mobile-ios-design/SKILL.md',
    'mobile-native/SKILL.md',
    'mobile-ui-testing-best-practices/SKILL.md',
    'modern-jetpack-compose/SKILL.md',
    'navigation-3/SKILL.md',
    'navigation-event/SKILL.md',
    'observability-and-instrumentation/SKILL.md',
    'performance-optimization/SKILL.md',
    'phone-number-verification/SKILL.md',
    'planning-and-task-breakdown/SKILL.md',
    'play-billing-library-version-upgrade/SKILL.md',
    'play-policy-insights/SKILL.md',
    'ponytail-audit/SKILL.md',
    'ponytail-debt/SKILL.md',
    'ponytail-gain/SKILL.md',
    'ponytail-help/SKILL.md',
    'ponytail-review/SKILL.md',
    'ponytail-task-to-pr/SKILL.md',
    'ponytail/SKILL.md',
    'projected-hardware/SKILL.md',
    'prototype/SKILL.md',
    'r8-analyzer/SKILL.md',
    'react-native-design/SKILL.md',
    'responsive-design/SKILL.md',
    'restore-credentials/SKILL.md',
    'review-animations/SKILL.md',
    'security-and-hardening/SKILL.md',
    'shipping-and-launch/SKILL.md',
    'skydoves-android-testing-skills-integration/SKILL.md',
    'source-driven-development/SKILL.md',
    'spec-driven-development/SKILL.md',
    'state-machine/SKILL.md',
    'test-driven-development/SKILL.md',
    'testing-setup/SKILL.md',
    'theme-colors/SKILL.md',
    'ui-effects-prompts/SKILL.md',
    'ui-testing-tools-selection/SKILL.md',
    'ui-ux-pro-max/SKILL.md',
    'unslop/SKILL.md',
    'using-agent-skills/SKILL.md',
    'variant/SKILL.md',
    'verified-email/SKILL.md',
    'visual-consistency/SKILL.md',
    'visual-design-foundations/SKILL.md',
    'visual-regression-testing/SKILL.md',
    'wear-compose-m3/SKILL.md',
    'wear-widgets/SKILL.md',
    'web-ui-testing-frameworks/SKILL.md',
]


class CatalogDataTests(unittest.TestCase):
    """Guards the maintained catalog and link data in the real repository."""

    @classmethod
    def setUpClass(cls):
        cls.repo = Path(__file__).resolve().parent.parent
        cls.catalog = cls.repo / 'catalog'
        cls.links = cls.catalog / 'links'

    def load(self, name):
        return json.loads((self.catalog / name).read_text(encoding='utf-8'))

    def link_urls(self):
        urls = []
        for name in ('skill-links.txt', 'pinned-links.txt'):
            text = (self.links / name).read_text(encoding='utf-8')
            urls.extend(line.strip() for line in text.splitlines()
                        if line.strip() and not line.strip().startswith('#'))
        return urls

    def test_every_maintained_catalog_json_file_parses(self):
        files = sorted(self.catalog.rglob('*.json'))
        self.assertTrue(files, 'no catalog JSON files found')
        for path in files:
            with self.subTest(path=path.relative_to(self.repo).as_posix()):
                json.loads(path.read_text(encoding='utf-8'))

    def test_items_json_has_no_duplicate_ids(self):
        items = self.load('items.json')
        ids = [item['id'] for item in items]
        duplicates = sorted({i for i in ids if ids.count(i) > 1})
        self.assertEqual(duplicates, [])

    def test_items_authorship_partition(self):
        items = self.load('items.json')
        counts = Counter(i['authorship'] for i in items)
        self.assertEqual(len(items), 284)
        self.assertEqual(counts['link-only'], 250)
        self.assertEqual(counts['original'], 34)
        self.assertEqual(set(counts), {'link-only', 'original'})

    def test_link_file_counts(self):
        stable = [u for u in (self.links / 'skill-links.txt').read_text(encoding='utf-8').splitlines()
                  if u.strip() and not u.strip().startswith('#')]
        pinned = [u for u in (self.links / 'pinned-links.txt').read_text(encoding='utf-8').splitlines()
                  if u.strip() and not u.strip().startswith('#')]
        self.assertEqual(len(stable), 205)
        self.assertEqual(len(pinned), 45)
        self.assertEqual(len(stable) + len(pinned), 250)

    def test_catalog_link_urls_match_link_files(self):
        items = self.load('items.json')
        catalog_urls = {i['raw_url'] for i in items if i['authorship'] == 'link-only'}
        file_urls = set(self.link_urls())
        self.assertEqual(catalog_urls, file_urls)

    def test_all_link_urls_are_raw_github(self):
        for url in self.link_urls():
            self.assertTrue(url.startswith('https://raw.githubusercontent.com/'), url)

    def test_original_catalog_paths_exist(self):
        items = self.load('items.json')
        originals = [i for i in items if i['authorship'] == 'original']
        self.assertEqual(len(originals), 34)
        for item in originals:
            path = self.repo / item['local_skill_path']
            self.assertTrue(path.is_file(), item['local_skill_path'])

    def test_original_catalog_records_match_skill_frontmatter(self):
        """The catalog must not drift from the skills it describes."""
        items = self.load('items.json')
        originals = [i for i in items if i['authorship'] == 'original']
        self.assertEqual(len(originals), 34)
        for item in originals:
            path = self.repo / item['local_skill_path']
            frontmatter = self.read_frontmatter(path)
            where = item['local_skill_path']
            self.assertEqual(path.parent.name, frontmatter.get('name'), where)
            self.assertEqual(item['name'], frontmatter.get('name'), where)
            self.assertEqual(item['category'], frontmatter.get('category'), where)

    @staticmethod
    def read_frontmatter(path):
        """Read the simple key/value frontmatter of a SKILL.md file."""
        text = path.read_text(encoding='utf-8')
        parts = text.split('---', 2)
        data = {}
        for line in parts[1].splitlines():
            if ':' not in line:
                continue
            key, _, value = line.partition(':')
            data[key.strip()] = value.strip().strip('"\'')
        return data

    def test_no_third_party_skill_bodies(self):
        third_party = self.repo / 'skills' / 'third-party'
        self.assertTrue(third_party.is_dir(), 'skills/third-party/ is missing')
        self.assertTrue((third_party / 'README.md').is_file(),
                        'skills/third-party/README.md is missing')

        # Collect every bundled SKILL.md body under skills/third-party/, normalized
        # to forward-slash relative paths and deterministically sorted so the
        # comparison is stable across Windows, Linux and macOS regardless of
        # directory enumeration order or path-separator conventions.
        found = sorted(
            skill_md.relative_to(third_party).as_posix()
            for skill_md in third_party.rglob('SKILL.md')
            if skill_md.is_file()
        )

        expected = sorted(APPROVED_THIRD_PARTY_SKILLS)
        self.assertEqual(
            found, expected,
            'bundled SKILL.md bodies under skills/third-party/ changed: %r' % expected,
        )

        # Repository policy has not changed: no skills/adapted/ directory.
        self.assertFalse((self.repo / 'skills' / 'adapted').exists(),
                         'skills/adapted/ must not exist')

    def test_no_link_record_has_a_local_skill_path(self):
        items = self.load('items.json')
        for item in items:
            if item['authorship'] == 'link-only':
                self.assertEqual(item.get('local_skill_path', ''), '')
                self.assertFalse(item.get('local_copy_included', False))

    def test_docs_index_has_expected_total(self):
        index = (self.repo / 'docs' / 'CATEGORY_INDEX.md').read_text(encoding='utf-8')
        self.assertIn('Total: **250** references.', index)
        self.assertIn('## Original Local Skills', index)
        self.assertIn('## External Skills (Links Only)', index)


class SyncScriptTests(unittest.TestCase):
    def test_real_repository_is_synchronized(self):
        repo = Path(__file__).resolve().parent.parent
        result = run(SYNC, repo)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('OK:', result.stdout)

    def test_detects_template_copy_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            modules = root / 'instructions' / 'modules'
            template = root / 'instructions' / 'opencode' / 'project-template' / 'agent-rules'
            modules.mkdir(parents=True)
            template.mkdir(parents=True)
            (modules / 'coding.md').write_text('# Coding Rules\n- one\n', encoding='utf-8')
            (template / 'coding.md').write_text('# Coding Rules\n- two\n', encoding='utf-8')
            result = run(SYNC, root)
            self.assertEqual(result.returncode, 1)
            self.assertIn('Template copy differs', result.stdout)


class SyncCollectionTests(unittest.TestCase):
    """The generated collection must agree with the catalog and the manifest."""

    @classmethod
    def setUpClass(cls):
        repo = Path(__file__).resolve().parent.parent
        cls.collection = json.loads((repo / 'sync' / 'collection.json').read_text(encoding='utf-8'))
        cls.manifest = json.loads((repo / 'sync' / 'manifest.json').read_text(encoding='utf-8'))
        items = json.loads((repo / 'catalog' / 'items.json').read_text(encoding='utf-8'))
        cls.catalog_sources = {}
        for item in items:
            if item.get('authorship') != 'link-only' or not item.get('repository'):
                continue
            repo_name = item['repository'].rstrip('/').split('github.com/')[-1]
            path = item.get('path') or ''
            if path == 'SKILL.md':
                path = '.'
            elif path.endswith('/SKILL.md'):
                path = path[: -len('/SKILL.md')]
            cls.catalog_sources.setdefault(
                item['name'],
                {
                    'type': 'github',
                    'repo': repo_name,
                    'ref': item.get('branch') or 'main',
                    'path': path,
                    **({'renameTo': item['rename_to']} if item.get('rename_to') else {}),
                    **({'sha256': item['sha256']} if item.get('sha256') else {}),
                },
            )

    def test_manifest_and_collection_list_the_same_skills(self):
        enabled = [
            skill['name'] for skill in self.collection['skills']
            if skill.get('enabled', True)
        ]
        self.assertEqual(enabled, [skill['name'] for skill in self.manifest['skills']])
        self.assertEqual(len(enabled), len(set(enabled)), 'duplicate skill name in the collection')

    def test_every_github_source_matches_the_catalog(self):
        for skill in self.collection['skills']:
            if skill['source']['type'] != 'github':
                continue
            self.assertEqual(
                skill['source'],
                self.catalog_sources.get(skill['name']),
                f"{skill['name']} is github-sourced but its catalog record differs",
            )

    def test_unresolved_skills_are_not_in_the_catalog(self):
        for skill in self.collection['skills']:
            if skill['source']['type'] != 'unresolved':
                continue
            self.assertNotIn(
                skill['name'],
                self.catalog_sources,
                f"{skill['name']} has a catalog record and must not stay unresolved",
            )


if __name__ == '__main__':
    unittest.main(verbosity=2)
