#!/usr/bin/env python3
"""Unit tests for the sync/ pipeline helpers and pure functions."""

import sys
import unittest
from pathlib import Path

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
