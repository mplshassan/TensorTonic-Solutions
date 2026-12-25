def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """

    gray_list = []
    
    for row in image:
        new_row = []
        for pixel in row:
            r = pixel[0]
            g = pixel[1]
            b = pixel[2]
            pixel = 0.299 * r + 0.587 * g + 0.114 * b
            new_row.append(pixel)
        gray_list.append(new_row)
    return gray_list