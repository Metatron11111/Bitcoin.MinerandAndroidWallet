from pathlib import Path
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = (
    ROOT
    / "Bitcoin.withMultidex.js-master(5).zip_unzipped"
    / "Bitcoin.withMultidex.js-master"
)
ARCHIVE = ROOT / "Bitcoin.withMultidex.js-master(5).zip"


def require_file(relative_path: str) -> None:
    path = ROOT / relative_path
    if not path.is_file():
        raise RuntimeError(f"missing required file: {relative_path}")


def main() -> int:
    try:
        require_file("LICENSE")
        require_file("Bitcoin.withMultidex.js-master(5).zip_unzipped/Bitcoin.withMultidex.js-master/README.md")
        require_file("Bitcoin.withMultidex.js-master(5).zip_unzipped/Bitcoin.withMultidex.js-master/Main.js")
        require_file("Bitcoin.withMultidex.js-master(5).zip_unzipped/Bitcoin.withMultidex.js-master/crypto.java.myapplication")

        if not ARCHIVE.is_file():
            raise RuntimeError(f"missing source archive: {ARCHIVE.name}")

        with zipfile.ZipFile(ARCHIVE) as archive:
            bad_member = archive.testzip()
            if bad_member:
                raise RuntimeError(f"corrupt archive member: {bad_member}")

            required_archive_members = {
                "Bitcoin.withMultidex.js-master/README.md",
                "Bitcoin.withMultidex.js-master/Main.js",
            }
            archive_members = set(archive.namelist())
            missing = sorted(required_archive_members - archive_members)
            if missing:
                raise RuntimeError(
                    "archive is missing required members: " + ", ".join(missing)
                )

        print("Repository validation passed.")
        print(f"Validated source archive: {ARCHIVE.name}")
        print(f"Validated source directory: {SOURCE_ROOT.relative_to(ROOT)}")
        return 0
    except (RuntimeError, zipfile.BadZipFile) as error:
        print(f"Repository validation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
