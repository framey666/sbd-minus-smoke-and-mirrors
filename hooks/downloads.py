"""Put the book's data files and scripts on the website, so readers can download them.

Why: GitHub is blocked on plenty of work networks. The website usually isn't,
so the files are served from the site itself, under files/.

What it does, at build time only:
    - copies the lists in data/ and lens/output/, the lens scripts and the
      licences into the site under files/
    - makes one zip of the lot (plus the manual's text), so a reader can grab
      everything in one go and still run the scripts from it

The originals in the repository stay the master copies; nothing is copied back.
Plain standard-library Python: no network, nothing run, nothing installed.
"""

import io
import logging
import os
import zipfile

from mkdocs.structure.files import File

log = logging.getLogger("mkdocs.hooks.downloads")

OUT = "files"  # served at <site>/files/
ZIP_NAME = "sbd-minus-smoke-and-mirrors-files.zip"

# (path in the repository, path under files/ on the site)
SINGLE_FILES = [
    ("data/evidence-tests.csv", "evidence-tests.csv"),
    ("data/def-stan-05-138-csf.csv", "def-stan-05-138-csf.csv"),
    ("lens/output/tests-by-csf-2.0.csv", "lens-output/tests-by-csf-2.0.csv"),
    ("lens/output/tests-by-csf-1.1.csv", "lens-output/tests-by-csf-1.1.csv"),
    ("lens/output/tests-by-caf-3.1.csv", "lens-output/tests-by-caf-3.1.csv"),
    ("lens/output/05-138-controls-and-tests.csv", "lens-output/05-138-controls-and-tests.csv"),
    ("lens/output/csf-2.0-outcomes-without-a-test.csv", "lens-output/csf-2.0-outcomes-without-a-test.csv"),
    ("lens/output/tests-without-a-05-138-link.csv", "lens-output/tests-without-a-05-138-link.csv"),
    ("data/examples/spanner-risks.csv", "examples/spanner-risks.csv"),
    ("data/examples/spanner-controls.csv", "examples/spanner-controls.csv"),
    ("lens/output/spanner-sro-view.csv", "lens-output/spanner-sro-view.csv"),
    ("lens/output/spanner-caat-view.csv", "lens-output/spanner-caat-view.csv"),
    ("lens/output/spanner-supplier-view.csv", "lens-output/spanner-supplier-view.csv"),
    ("data/examples/spanner-golive-risks.csv", "examples/spanner-golive-risks.csv"),
    ("data/examples/spanner-golive-controls.csv", "examples/spanner-golive-controls.csv"),
    ("lens/output/spanner-golive-sro-view.csv", "lens-output/spanner-golive-sro-view.csv"),
    ("lens/output/spanner-golive-caat-view.csv", "lens-output/spanner-golive-caat-view.csv"),
    ("data/examples/drone-risks.csv", "examples/drone-risks.csv"),
    ("data/examples/drone-controls.csv", "examples/drone-controls.csv"),
    ("lens/output/drone-sro-view.csv", "lens-output/drone-sro-view.csv"),
    ("lens/output/drone-caat-view.csv", "lens-output/drone-caat-view.csv"),
    ("lens/output/drone-supplier-view.csv", "lens-output/drone-supplier-view.csv"),
    ("lens/sbd_data.py", "lens/sbd_data.py"),
    ("lens/build_all.py", "lens/build_all.py"),
    ("lens/build_appendix.py", "lens/build_appendix.py"),
    ("lens/lens_framework.py", "lens/lens_framework.py"),
    ("lens/lens_supplier.py", "lens/lens_supplier.py"),
    ("lens/lens_gaps.py", "lens/lens_gaps.py"),
    ("lens/lens_capability.py", "lens/lens_capability.py"),
    # Served as .txt so browsers show them rather than treating them as pages.
    ("LICENSE", "LICENSE-code-MIT.txt"),
    ("LICENSE-CONTENT.md", "LICENSE-content-CC-BY-4.0.txt"),
]

# What goes in the zip, keeping the repository's folder layout so the
# scripts still work from an unzipped copy.
ZIP_TOP_FILES = ["README.md", "LICENSE", "LICENSE-CONTENT.md"]
ZIP_FOLDERS = [("data", ".csv"), ("data/examples", ".csv"), ("lens", ".py"), ("lens/output", ".csv"), ("docs/manual", ".md")]

# A fixed date inside the zip, so the same files always make the same zip.
ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def _root(config):
    return os.path.dirname(os.path.abspath(config["config_file_path"]))


def _zip_members(root):
    members = list(ZIP_TOP_FILES)
    for folder, ext in ZIP_FOLDERS:
        for name in sorted(os.listdir(os.path.join(root, folder))):
            if name.endswith(ext) and os.path.isfile(os.path.join(root, folder, name)):
                members.append(folder + "/" + name)
    return members


def _make_zip(root):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for member in _zip_members(root):
            with open(os.path.join(root, member), "rb") as f:
                info = zipfile.ZipInfo("sbd-minus-smoke-and-mirrors/" + member, ZIP_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, f.read())
    return buffer.getvalue()


def on_files(files, config):
    root = _root(config)
    for source, served in SINGLE_FILES:
        path = os.path.join(root, source)
        if not os.path.isfile(path):
            log.error("Download file missing: %s", source)
            continue
        files.append(File.generated(config, OUT + "/" + served, abs_src_path=path))
    files.append(File.generated(config, OUT + "/" + ZIP_NAME, content=_make_zip(root)))
    return files
