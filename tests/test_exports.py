from __future__ import annotations

import json
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.check_publications import load_papers
from scripts.render_exports import ATOM_NAMESPACE, check_outputs, load_manifest, rendered_outputs


class PublicationExportTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name) / "repo"
        source = Path(__file__).resolve().parents[1]
        shutil.copytree(source, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def outputs(self) -> dict[str, Path]:
        return {
            "CITATION.bib": self.root / "CITATION.bib",
            "atom.xml": self.root / "atom.xml",
            "publications.jsonld": self.root / "publications.jsonld",
        }

    def test_generated_exports_are_current(self) -> None:
        data = load_manifest(self.root / "publications.json")
        self.assertEqual(check_outputs(rendered_outputs(data), self.outputs()), [])

    def test_examples_are_distinct_from_publication_identity(self) -> None:
        data = load_manifest(self.root / "publications.json")
        articles = json.loads(rendered_outputs(data)["publications.jsonld"])["itemListElement"]
        for paper, entry in zip(data["papers"], articles, strict=True):
            article = entry["item"]
            self.assertEqual(article["sameAs"], paper["archive_repository"])
            notebook = article["subjectOf"]
            self.assertEqual(notebook["@type"], "LearningResource")
            self.assertEqual(notebook["url"], paper["example"]["notebook"])
            self.assertEqual(notebook["name"], paper["example"]["task"])

    def test_mismatched_example_fails(self) -> None:
        path = self.root / "publications.json"
        data = load_manifest(path)
        first, second = [p["example"] for p in data["papers"][:2]]
        second["output"] = first["output"]
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "output does not match"):
            load_manifest(path)
        second["notebook"] = first["notebook"]
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate notebook"):
            load_manifest(path)

    def test_stale_export_fails(self) -> None:
        data = load_manifest(self.root / "publications.json")
        path = self.root / "CITATION.bib"
        path.write_text(path.read_text(encoding="utf-8") + "\n% stale\n", encoding="utf-8")
        self.assertIn("stale generated export: CITATION.bib", check_outputs(rendered_outputs(data), self.outputs()))

    def test_duplicate_identity_fails(self) -> None:
        path = self.root / "publications.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["papers"][1]["doi"] = data["papers"][0]["doi"]
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate doi"):
            load_manifest(path)

    def test_doi_identity_collisions_across_fields_fail(self) -> None:
        path = self.root / "publications.json"
        original = path.read_text(encoding="utf-8")
        for earlier, later in (("version_doi", "version_doi"),
                               ("doi", "version_doi"),
                               ("version_doi", "doi")):
            with self.subTest(earlier=earlier, later=later):
                data = json.loads(original)
                data["papers"][1][later] = data["papers"][0][earlier]
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, f"duplicate {later}"):
                    load_manifest(path)
                with self.assertRaisesRegex(ValueError, f"duplicate {later}"):
                    load_papers(self.root)

    def test_version_doi_is_required_and_distinct_from_concept_doi(self) -> None:
        path = self.root / "publications.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["papers"][0].pop("version_doi", None)
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing fields.*version_doi"):
            load_manifest(path)

        data = json.loads((Path(__file__).resolve().parents[1] / "publications.json").read_text(encoding="utf-8"))
        data["papers"][0]["version_doi"] = data["papers"][0]["doi"]
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "concept DOI and version DOI must differ"):
            load_manifest(path)

    def test_invalid_publication_date_fails(self) -> None:
        for invalid_date in ("2026-7-30", "2026-02-30"):
            with self.subTest(publication_date=invalid_date):
                path = self.root / "publications.json"
                data = json.loads(path.read_text(encoding="utf-8"))
                data["papers"][0]["publication_date"] = invalid_date
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "valid YYYY-MM-DD date"):
                    load_manifest(path)

    def test_non_hermes_canonical_page_fails(self) -> None:
        path = self.root / "publications.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["papers"][0]["canonical_page"] = "https://example.com/paper"
        path.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unsupported canonical paper page"):
            load_manifest(path)

    def test_atom_namespace_fields_and_order(self) -> None:
        data = load_manifest(self.root / "publications.json")
        root = ET.fromstring(rendered_outputs(data)["atom.xml"])
        atom = {"atom": ATOM_NAMESPACE}

        self.assertEqual(root.tag, f"{{{ATOM_NAMESPACE}}}feed")
        self.assertEqual(
            root.findtext("atom:title", namespaces=atom),
            "Hermes Labs Research Publications",
        )
        self.assertEqual(
            root.findtext("atom:id", namespaces=atom),
            "https://hermes-labs.ai/atom.xml",
        )
        self.assertEqual(
            root.findtext("atom:updated", namespaces=atom),
            "2026-08-06T00:00:00Z",
        )
        self.assertEqual(
            [
                (link.get("rel"), link.get("href"))
                for link in root.findall("atom:link", atom)
            ],
            [
                ("self", "https://hermes-labs.ai/atom.xml"),
                ("alternate", "https://hermes-labs.ai/research"),
            ],
        )

        entries = root.findall("atom:entry", atom)
        expected_papers = sorted(
            data["papers"],
            key=lambda paper: (
                -int(paper["publication_date"].replace("-", "")),
                paper["slug"],
            ),
        )
        self.assertEqual(
            [entry.findtext("atom:title", namespaces=atom) for entry in entries],
            [paper["title"] for paper in expected_papers],
        )
        for entry, paper in zip(entries, expected_papers, strict=True):
            doi_url = f"https://doi.org/{paper['doi']}"
            version_doi_url = f"https://doi.org/{paper['version_doi']}"
            timestamp = paper["publication_date"] + "T00:00:00Z"
            self.assertEqual(entry.findtext("atom:id", namespaces=atom), doi_url)
            self.assertEqual(
                [link.attrib for link in entry.findall("atom:link", atom)],
                [
                    {"rel": "alternate", "href": paper["canonical_page"]},
                    {"rel": "related", "href": doi_url},
                    {
                        "rel": "related",
                        "href": version_doi_url,
                        "title": "Current version DOI",
                    },
                    {
                        "rel": "related",
                        "href": paper["example"]["notebook"],
                        "title": "Notebook — " + paper["example"]["task"],
                    },
                ],
            )
            self.assertEqual(
                entry.findtext("atom:summary", namespaces=atom),
                paper["evidence_role"],
            )
            self.assertEqual(
                entry.findtext("atom:author/atom:name", namespaces=atom),
                data["author"]["name"],
            )
            self.assertEqual(
                entry.findtext("atom:author/atom:uri", namespaces=atom),
                data["author"]["orcid"],
            )
            self.assertEqual(entry.findtext("atom:published", namespaces=atom), timestamp)
            self.assertEqual(entry.findtext("atom:updated", namespaces=atom), timestamp)

    def test_atom_is_deterministic_across_manifest_order(self) -> None:
        data = load_manifest(self.root / "publications.json")
        expected = rendered_outputs(data)["atom.xml"]
        data["papers"].reverse()
        self.assertEqual(rendered_outputs(data)["atom.xml"], expected)

    def test_jsonld_license_derives_from_manifest(self) -> None:
        data = load_manifest(self.root / "publications.json")
        data["papers"][0]["license"] = "CC0-1.0"
        jsonld = json.loads(rendered_outputs(data)["publications.jsonld"])
        self.assertEqual(
            jsonld["itemListElement"][0]["item"]["license"],
            "https://creativecommons.org/publicdomain/zero/1.0/",
        )

    def test_jsonld_links_each_canonical_edition(self) -> None:
        data = load_manifest(self.root / "publications.json")
        jsonld = json.loads(rendered_outputs(data)["publications.jsonld"])
        self.assertEqual(
            {
                entry["item"]["@id"]: entry["item"]["mainEntityOfPage"]
                for entry in jsonld["itemListElement"]
            },
            {
                f"https://doi.org/{paper['doi']}": paper["canonical_page"]
                for paper in data["papers"]
            },
        )

    def test_jsonld_uses_concept_doi_as_identity_and_exposes_version_doi(self) -> None:
        data = load_manifest(self.root / "publications.json")
        item = json.loads(rendered_outputs(data)["publications.jsonld"])["itemListElement"][0]["item"]
        self.assertEqual(item["@id"], "https://doi.org/10.5281/zenodo.18867693")
        self.assertEqual(item["url"], "https://doi.org/10.5281/zenodo.18867693")
        self.assertEqual(
            item["identifier"],
            [
                {"@type": "PropertyValue", "propertyID": "DOI", "value": "10.5281/zenodo.18867693"},
                {
                    "@type": "PropertyValue",
                    "propertyID": "version DOI",
                    "value": "10.5281/zenodo.18867694",
                },
            ],
        )

    def test_bibtex_does_not_relabel_unknown_publication_type(self) -> None:
        data = load_manifest(self.root / "publications.json")
        data["papers"][0]["publication_type"] = "report"
        bibtex = rendered_outputs(data)["CITATION.bib"]
        first_record = bibtex.split("\n\n", 1)[0]
        self.assertIn("note         = {report}", first_record)
        self.assertNotIn("note         = {Preprint}", first_record)


if __name__ == "__main__":
    unittest.main()
