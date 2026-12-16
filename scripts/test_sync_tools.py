#!/usr/bin/env python3
"""Unit tests for the sync/ pipeline helpers and pure functions."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SYNC = ROOT / "sync"
sys.path.insert(0, str(SYNC))

import _common as common
import build_collection
import generate_manifest
import prune_optional
import verify_installed


class SyncModuleSurfaceTests(unittest.TestCase):
    def test_verify_installed_exposes_manifest_path(self):
        self.assertEqual("manifest.json", verify_installed.MANIFEST.name)

    def test_prune_optional_is_link_false_for_real_directory(self):
        self.assertFalse(prune_optional.is_link(ROOT))


class NormalizedHashTests(unittest.TestCase):
    def test_crlf_and_lf_hash_the_same(self):
        self.assertEqual(
            common.normalized_sha256(b"a\r\nb\r\n"),
            common.normalized_sha256(b"a\nb\n"),
        )

    def test_different_content_differs(self):
        self.assertNotEqual(
            common.normalized_sha256(b"a\n"),
            common.normalized_sha256(b"b\n"),
        )


class CatalogSourceTests(unittest.TestCase):
    def test_original_records_are_not_upstream_sources(self):
        item = {
            "name": "x",
            "authorship": "original",
            "repository": "https://github.com/o/r",
            "path": "skills/x/SKILL.md",
        }
        self.assertIsNone(common.catalog_source(item))

    def test_root_skill_md_becomes_dot(self):
        item = {
            "name": "x",
            "authorship": "link-only",
            "repository": "https://github.com/o/r",
            "path": "SKILL.md",
        }
        self.assertEqual(".", common.catalog_source(item)["path"])

    def test_nested_skill_md_strips_the_file(self):
        item = {
            "name": "x",
            "authorship": "link-only",
            "repository": "https://github.com/o/r",
            "path": "plugin/skills/x/SKILL.md",
        }
        self.assertEqual("plugin/skills/x", common.catalog_source(item)["path"])

    def test_lowercase_skill_md_is_normalised(self):
        item = {
            "name": "x",
            "authorship": "link-only",
            "repository": "https://github.com/o/r",
            "path": "graphify/skill.md",
        }
        self.assertEqual("graphify", common.catalog_source(item)["path"])

    def test_non_skill_path_is_empty(self):
        item = {
            "name": "x",
            "authorship": "link-only",
            "repository": "https://github.com/o/r",
            "path": "README.md",
        }
        self.assertEqual("", common.catalog_source(item)["path"])


class BuildCollectionManifestTests(unittest.TestCase):
    def _collection(self):
        return {
            "generatedAt": "2026-01-01",
            "machines": ["test"],
            "appManaged": {"cindySkills": [], "codexSkills": []},
            "cindyPlugins": [],
            "opencodePlugins": [],
            "opendesignPlugins": [],
            "skills": [
                {
                    "name": "demo",
                    "enabled": True,
                    "authorship": "third-party",
                    "source": {
                        "type": "github",
                        "repo": "o/r",
                        "ref": "main",
                        "path": "skills/demo",
                    },
                    "install": {"root": "opencode"},
                    "machines": ["test"],
                    "sha256": {},
                }
            ],
        }

    def test_existing_manifest_hash_is_reused_without_network(self):
        manifest = build_collection.install_manifest(
            self._collection(),
            {"skills": [{"name": "demo", "sha256": "abc"}]},
        )
        self.assertEqual("abc", manifest["skills"][0]["sha256"])

    def test_source_sha_wins_over_existing_manifest(self):
        collection = self._collection()
        collection["skills"][0]["source"]["sha256"] = "from-catalog"
        manifest = build_collection.install_manifest(
            collection, {"skills": [{"name": "demo", "sha256": "old"}]}
        )
        self.assertEqual("from-catalog", manifest["skills"][0]["sha256"])

    def test_allow_network_false_never_resolves_upstream(self):
        with mock.patch.object(
            build_collection, "upstream_skill_hash", side_effect=AssertionError("network")
        ):
            manifest = build_collection.install_manifest(
                self._collection(), {"skills": []}, allow_network=False
            )
        self.assertEqual("", manifest["skills"][0]["sha256"])

    def test_network_is_used_when_allowed(self):
        with mock.patch.object(
            build_collection, "upstream_skill_hash", return_value="upstream"
        ) as upstream:
            manifest = build_collection.install_manifest(self._collection())
        self.assertEqual("upstream", manifest["skills"][0]["sha256"])
        upstream.assert_called_once()

    def test_require_upstream_raises_when_hash_is_unresolved(self):
        with mock.patch.object(build_collection, "upstream_skill_hash", return_value=""):
            with self.assertRaises(common.DataError) as caught:
                build_collection.install_manifest(
                    self._collection(), require_upstream=True
                )
        self.assertIn("demo", str(caught.exception))

    def test_require_upstream_accepts_resolved_hash(self):
        with mock.patch.object(
            build_collection, "upstream_skill_hash", return_value="upstream"
        ):
            manifest = build_collection.install_manifest(
                self._collection(), require_upstream=True
            )
        self.assertEqual("upstream", manifest["skills"][0]["sha256"])


class CheckModeTests(unittest.TestCase):
    """--check must be a pure read, even when manifest.json is missing."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        sync = root / "sync"
        (sync / "machines").mkdir(parents=True)
        (root / "catalog").mkdir()
        (root / "catalog" / "items.json").write_text("[]\n", encoding="utf-8")
        snapshot = {
            "machineId": "m1",
            "skills": [
                {
                    "name": "demo",
                    "sha256": "",
                    "authorship": "third-party",
                    "source": {
                        "type": "github",
                        "repo": "o/r",
                        "ref": "main",
                        "path": "skills/demo",
                    },
                    "root": "opencode",
                }
            ],
        }
        (sync / "machines" / "m1.json").write_text(
            json.dumps(snapshot), encoding="utf-8"
        )
        self.collection = sync / "collection.json"
        self.manifest = sync / "manifest.json"
        self.unresolved = sync / "unresolved.md"
        self.cache = sync / "source-hashes.json"
        self._patches = [
            mock.patch.object(build_collection, "SYNC_DIR", sync),
            mock.patch.object(build_collection, "MACHINES_DIR", sync / "machines"),
            mock.patch.object(build_collection, "COLLECTION", self.collection),
            mock.patch.object(build_collection, "MANIFEST", self.manifest),
            mock.patch.object(build_collection, "UNRESOLVED", self.unresolved),
            mock.patch.object(build_collection, "PLUGINS", sync / "cindy-plugins.json"),
            mock.patch.object(build_collection, "OPTIONAL", sync / "optional.json"),
            mock.patch.object(build_collection, "HASH_CACHE", self.cache),
        ]
        for patcher in self._patches:
            patcher.start()
            self.addCleanup(patcher.stop)

    def run_main(self, *args):
        with mock.patch.object(sys, "argv", ["build-collection.py", *args]):
            return build_collection.main()

    def write_outputs(self):
        with mock.patch.object(
            build_collection, "upstream_skill_hash", return_value="upstream"
        ):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(0, self.run_main())

    def test_check_with_manifest_is_pure_and_repeatable(self):
        self.write_outputs()
        before = {
            path: path.read_bytes()
            for path in (self.collection, self.manifest, self.unresolved)
        }
        with mock.patch.object(
            build_collection, "upstream_skill_hash", side_effect=AssertionError("network")
        ):
            self.assertEqual(0, self.run_main("--check"))
            self.assertEqual(0, self.run_main("--check"))
        for path, data in before.items():
            self.assertEqual(data, path.read_bytes())
        self.assertFalse(self.cache.exists())

    def test_check_does_not_read_hash_cache(self):
        self.write_outputs()
        with mock.patch.object(
            build_collection, "load_hash_cache", side_effect=AssertionError("cache read")
        ):
            self.assertEqual(0, self.run_main("--check"))

    def test_check_without_manifest_is_stale_and_writes_nothing(self):
        self.write_outputs()
        self.manifest.unlink()
        with mock.patch.object(
            build_collection, "upstream_skill_hash", side_effect=AssertionError("network")
        ):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(1, self.run_main("--check"))
        self.assertIn("manifest.json", output.getvalue())
        self.assertFalse(self.cache.exists())

    def test_check_with_incomplete_manifest_does_not_call_network(self):
        self.write_outputs()
        data = json.loads(self.manifest.read_text(encoding="utf-8"))
        data["skills"] = []
        self.manifest.write_text(json.dumps(data), encoding="utf-8")
        with mock.patch.object(
            build_collection, "upstream_skill_hash", side_effect=AssertionError("network")
        ):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(1, self.run_main("--check"))
        self.assertIn("manifest.json", output.getvalue())
        self.assertFalse(self.cache.exists())

    def test_check_rejects_require_upstream_flag(self):
        with mock.patch.object(
            sys,
            "argv",
            ["build-collection.py", "--check", "--require-upstream-hashes"],
        ):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    build_collection.main()

    def test_require_upstream_flag_fails_without_upstream(self):
        with mock.patch.object(build_collection, "upstream_skill_hash", return_value=""):
            error = io.StringIO()
            with contextlib.redirect_stderr(error):
                self.assertEqual(1, self.run_main("--require-upstream-hashes"))
        self.assertIn("cannot resolve upstream hashes", error.getvalue())

    def test_check_reports_each_stale_output(self):
        self.write_outputs()
        for path in (self.collection, self.manifest, self.unresolved):
            original = path.read_text(encoding="utf-8")
            path.write_text(original + " ", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(1, self.run_main("--check"))
            self.assertIn(path.name, output.getvalue())
            path.write_text(original, encoding="utf-8")
            self.assertEqual(0, self.run_main("--check"))

    def write_existing_collection(self, source):
        existing = {
            "skills": [
                {
                    "name": "demo",
                    "enabled": True,
                    "authorship": "third-party",
                    "source": source,
                    "install": {"root": "opencode"},
                    "machines": ["m1"],
                    "sha256": {},
                }
            ]
        }
        self.collection.write_text(json.dumps(existing), encoding="utf-8")

    def write_link_only_catalog(self):
        catalog = [
            {
                "name": "demo",
                "authorship": "link-only",
                "repository": "https://github.com/o/r",
                "branch": "main",
                "path": "skills/demo/SKILL.md",
            }
        ]
        (Path(self._tmp.name) / "catalog" / "items.json").write_text(
            json.dumps(catalog), encoding="utf-8"
        )

    def test_stale_repo_source_uses_catalog_upstream(self):
        self.write_existing_collection(
            {
                "type": "repo",
                "repo": "DracieVajko/Dracievajko-SkillsSet",
                "ref": "master",
                "path": "skills/third-party/demo",
            }
        )
        self.write_link_only_catalog()
        built = build_collection.build()
        demo = next(skill for skill in built["skills"] if skill["name"] == "demo")
        self.assertEqual("github", demo["source"]["type"])
        self.assertEqual("o/r", demo["source"]["repo"])

    def test_existing_repo_folder_keeps_repo_source(self):
        repo_dir = Path(self._tmp.name) / "skills" / "third-party" / "demo"
        repo_dir.mkdir(parents=True)
        self.write_existing_collection(
            {
                "type": "repo",
                "repo": "DracieVajko/Dracievajko-SkillsSet",
                "ref": "master",
                "path": "skills/third-party/demo",
            }
        )
        self.write_link_only_catalog()
        built = build_collection.build()
        demo = next(skill for skill in built["skills"] if skill["name"] == "demo")
        self.assertEqual("repo", demo["source"]["type"])


class GenerateManifestSourceTests(unittest.TestCase):
    def test_original_skill_maps_to_repo_copy(self):
        source, authorship = generate_manifest.resolve_source(
            "mine", {"mine"}, set(), {}
        )
        self.assertEqual("repo", source["type"])
        self.assertEqual("original", authorship)

    def test_catalog_skill_maps_to_github(self):
        source, authorship = generate_manifest.resolve_source(
            "external", set(), set(), {"external": {"type": "github", "repo": "o/r",
                                                    "ref": "main", "path": "skills/x"}}
        )
        self.assertEqual("github", source["type"])
        self.assertEqual("third-party", authorship)

    def test_unknown_skill_is_unresolved(self):
        source, authorship = generate_manifest.resolve_source("mystery", set(), set(), {})
        self.assertEqual("unresolved", source["type"])
        self.assertEqual("unknown", authorship)


if __name__ == "__main__":
    unittest.main()
