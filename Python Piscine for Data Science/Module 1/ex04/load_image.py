import numpy as np
from PIL import Image, UnidentifiedImageError


def ft_load(path: str) -> np.ndarray:
    """Load an image, print its shape and return its RGB pixels.

    JPG/JPEG (and PNG) images are handled. Raises an exception with a
    clear message if the path is invalid or the file can't be read.
    """
    if not isinstance(path, str):
        raise TypeError("the path must be a string")
    try:
        with Image.open(path) as image:
            if image.format not in ("JPEG", "PNG"):
                raise ValueError(f"unsupported image format: {image.format}")
            pixels = np.array(image.convert("RGB"))
    except FileNotFoundError:
        raise FileNotFoundError(f"file not found: '{path}'") from None
    except IsADirectoryError:
        raise ValueError(f"'{path}' is a directory, not an image") from None
    except PermissionError:
        raise PermissionError(f"permission denied: '{path}'") from None
    except UnidentifiedImageError:
        raise ValueError(f"'{path}' is not a valid image") from None
    except OSError as error:
        raise ValueError(f"can't read '{path}': {error}") from None
    print(f"The shape of image is: {pixels.shape}")
    return pixels


def main() -> None:
    """Run the subject example and handle any error."""
    try:
        print(ft_load("landscape.jpg"))
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
