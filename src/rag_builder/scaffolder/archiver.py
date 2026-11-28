import zipfile
import shutil
from pathlib import Path

def compress_project_to_zip(source_dir: Path, clean_source: bool = True) -> Path:
    """فشرده‌سازی دایرکتوری در یک فایل .zip و پاکسازی پوشه موقت در صورت درخواست."""
    zip_path = source_dir.parent / f"{source_dir.name}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file_path in source_dir.rglob("*"):
            arcname = file_path.relative_to(source_dir)
            zipf.write(file_path, arcname)

    if clean_source:
        shutil.rmtree(source_dir)

    return zip_path