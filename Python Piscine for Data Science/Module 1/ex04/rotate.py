import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def to_grey(array: np.ndarray) -> np.ndarray:
    """Convert an RGB image (H, W, 3) to a grey image of shape (H, W, 1)."""
    weights = np.array([0.299, 0.587, 0.114])
    grey = np.rint(np.dot(array[:, :, :3], weights))
    return grey.astype(np.uint8)[:, :, np.newaxis]


def cut_square(array: np.ndarray, top: int, left: int,
               size: int) -> np.ndarray:
    """Return the size x size square of the image starting at (top, left)."""
    height, width = array.shape[:2]
    if top < 0 or left < 0 or size <= 0:
        raise ValueError("the square must have positive coordinates")
    if top + size > height or left + size > width:
        raise ValueError("the square is outside of the image")
    return array[top:top + size, left:left + size]


def transpose(matrix: np.ndarray) -> np.ndarray:
    """Transpose a 2D array by hand: result[col][row] = matrix[row][col]."""
    if matrix.ndim != 2:
        raise ValueError("only 2D arrays can be transposed")
    rows, cols = matrix.shape
    result = [[matrix[row][col] for row in range(rows)]
              for col in range(cols)]
    return np.array(result, dtype=matrix.dtype)


def main() -> None:
    """Load animal.jpeg, cut a square, transpose it and display it."""
    try:
        array = ft_load("animal.jpeg")
        grey = to_grey(array)
        height, width = grey.shape[:2]
        size = min(400, height, width)
        top = min(100, height - size)
        left = min(450, width - size)
        square = cut_square(grey, top, left, size)
        print(f"The shape of image is: {square.shape}")
        print(square)
        transposed = transpose(square[:, :, 0])
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)
        plt.imshow(transposed, cmap="gray")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
