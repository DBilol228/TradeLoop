from io import BytesIO
from pathlib import Path
from uuid import uuid4
import warnings
from fastapi import HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from typing import Literal

MEDIA_DIR = Path(__file__).resolve().parents[1] / "media"
MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PIXELS = 20_000_000

async def save_image(
    file: UploadFile,
    folder_name: Literal["listings", "avatars"]
):
    try:
        content = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Maximum image size is 5 MB")
    extensions = {
        "JPEG": ".jpg",
        "PNG": ".png",
        "WEBP": ".webp"
    }
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(BytesIO(content)) as image:
                image_format = image.format
                if image_format not in extensions:
                    raise HTTPException(
                        status_code=400,
                        detail="Only JPEG, PNG and WebP images are allowed"
                    )
                if image.width * image.height > MAX_PIXELS:
                    raise HTTPException(
                        status_code=400,
                        detail="Image dimensions are too large"
                    )
                image.load()
                clean_image = image.convert(
                    "RGB" if image_format == "JPEG" else "RGBA"
                )
        output = BytesIO()
        clean_image.save(output, format=image_format)
    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning
    ):
        raise HTTPException(status_code=400, detail="Invalid image")
    folder = MEDIA_DIR / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    filename = uuid4().hex + extensions[image_format]
    path = folder / filename
    try:
        path.write_bytes(output.getvalue())
    except OSError:
        path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="Could not save image")
    return path, f"/media/{folder_name}/{filename}"

async def save_listing_image(file: UploadFile):
    return await save_image(file, "listings")

async def save_avatar_image(file: UploadFile):
    return await save_image(file, "avatars")