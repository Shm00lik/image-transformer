from PIL import Image
from typing import Dict, Tuple


GRAYSCALE_MODE = "L"


def is_same_size(*images: Image.Image) -> bool:
    for i in range(1, len(images)):
        if images[i].size != images[i - 1].size:
            return False

    return True


def gray_image(image: Image.Image) -> Image.Image:
    return image.convert(GRAYSCALE_MODE)


def get_graysacle_pixel_to_value_dict(image: Image.Image) -> Dict[Tuple[int, int], int]:
    result: Dict[Tuple[int, int], int] = {}

    if image.mode != GRAYSCALE_MODE:
        image = gray_image(image)

    width, height = image.size

    for x in range(width):
        for y in range(height):
            pose = (x, y)
            result[pose] = int(str(image.getpixel(pose)))

    return result


def main() -> None:
    target_image = Image.open("./images/target.jpg")
    source_image = Image.open("./images/source.jpg")

    result = Image.new("RGB", target_image.size)

    if not is_same_size(target_image, source_image):
        return print("The images must have the same size!")

    print(get_graysacle_pixel_to_value_dict(target_image))


if __name__ == "__main__":
    main()
