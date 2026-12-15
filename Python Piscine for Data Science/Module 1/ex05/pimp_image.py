import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def check_image(array: np.ndarray) -> None:
    """Check that array is an RGB image array of shape (H, W, 3)."""
    if not isinstance(array, np.ndarray):
        raise TypeError("the image must be a numpy array")
    if array.ndim != 3 or array.shape[2] != 3:
        raise ValueError("the image must have the shape (height, width, 3)")


def show_image(image: np.ndarray) -> None:
    """Display an image with matplotlib."""
    plt.imshow(image)
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Invert the color of the image received and display it."""
    check_image(array)
    inverted = 255 - array
    show_image(inverted)
    return inverted


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keep only the red channel of the image received and display it."""
    check_image(array)
    red = array * np.array([1, 0, 0], dtype=array.dtype)
    show_image(red)
    return red


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keep only the green channel of the image received and display it."""
    check_image(array)
    green = array.copy()
    green[:, :, 0] = green[:, :, 0] - green[:, :, 0]
    green[:, :, 2] = green[:, :, 2] - green[:, :, 2]
    show_image(green)
    return green


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keep only the blue channel of the image received and display it."""
    check_image(array)
    blue = array.copy()
    blue[:, :, 0] = 0
    blue[:, :, 1] = 0
    show_image(blue)
    return blue


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Turn the image received into shades of grey and display it."""
    check_image(array)
    grey = np.sum(array, axis=2, dtype=float) / 3
    grey = np.stack([grey, grey, grey], axis=2).astype(array.dtype)
    show_image(grey)
    return grey


def main() -> None:
    """Load landscape.jpg and apply every filter to it."""
    try:
        array = ft_load("landscape.jpg")
        print(array)
        show_image(array)
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
