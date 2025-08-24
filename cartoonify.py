# This is a sample Python script.
import copy
import math
import sys

import ex5_helper
from ex5_helper import *

WHITE_COLOR = 255
BLACK_COLOR = 0


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def separate_channels(image):
    """That receives an image) 3D list (channels that are X columns X rows and returns a 3D list,
Columns whose dimensions are X rows and X channels, that is, a list of two-dimensional images, each of which represents a color channel
Single"""
    lst_final = []
    for row in range(len(image[0][0])):
        lst_1 = []
        for column in range(len(image)):
            lst_2 = []
            for channel in range(len(image[0])):
                lst_2.append(image[column][channel][row])
            lst_1.append(lst_2)
        lst_final.append(lst_1)
    return lst_final


def combine_channels(channels):
    """Which does the opposite of the previous function, i.e. gets a channel-length list of two-dimensional images
Which consists of individual color channels, and unifies them into a single color image with dimensions of X columns X rows
.channels"""
    lst_final = []
    for row in range(len(channels[0])):
        lst_1 = []
        for column in range(len(channels[0][0])):
            lst_2 = []
            for channel in range(len(channels)):
                lst_2.append(channels[channel][row][column])
            lst_1.append(lst_2)
        lst_final.append(lst_1)
    return lst_final


def blur_kernel(size):
    """Returns a size X size smoothing kernel as a list of lists.
The skating kernel we will use in the exercise will not be the Gaussian kernel we saw in the exercise, but the average kernel of all the neighbors in the form
1 is equal, meaning each cell in the kernel contains the value
size2"""
    lst_final = []
    x = (1 / (int(size) ** 2))
    for k in range(int(size)):
        lst = []
        for i in range(int(size)):
            lst.append(x)
        lst_final.append(lst)
    return lst_final


def RGB2grayscale(colored_image):
    """The function receives a color image (3D list as explained above (and returns an image in black and white)
Dimensional ("""
    lst_final = []
    for row in range(len(colored_image)):
        lst1 = []
        for column in range(len(colored_image[0])):
            lst1.append(round((colored_image[row][column][0] * 0.299) + (
                    colored_image[row][column][1] * 0.587) + (
                                      colored_image[row][column][
                                          2] * 0.114)))
        lst_final.append(lst1)
    return lst_final


def apply_kernel(image, kernal):
    """The function receives an image with a single color channel (ie a two-dimensional list (and a kernel) is also a two-dimensional list (, and returns
An image the same size as the original image, with the pixel [column] [row [image_new calculated using
The kernel on it,"""
    off = len(kernal) // 2
    new_image = copy.deepcopy(image)
    for n in range(len(image)):
        for m in range(len(image[0])):
            sum = 0
            for z in range(len(kernal)):
                for a in range(len(kernal[0])):
                    if n + z - off < 0 or n + z - off >= len(image):
                        sum += image[n][m] * kernal[z][a]
                    elif m + a - off < 0 or m + a - off >= len(image[0]):
                        sum += image[n][m] * kernal[z][a]
                    else:
                        sum += image[n + z - off][m + a - off] * kernal[z][a]

            if sum > WHITE_COLOR:
                new_image[n][m] = WHITE_COLOR
            elif sum < BLACK_COLOR:
                new_image[n][m] = BLACK_COLOR
            else:
                new_image[n][m] = round(sum)

    return new_image


def rotate_90(image, direction):
    """Which receives an image and direction (a string that is 'R' or 'L)' and returns a similar image, rotates 90 degrees in the desired direction"""
    lst_final = []
    if direction == "R":
        for i in range(len(image[0])):
            lst1 = []
            for j in range(len(image)):
                lst1.append(image[j][i])
            lst_final.append(lst1[::-1])
        return lst_final
    elif direction == "L":
        for i in range(len(image[0])):
            lst1 = []
            for j in range(len(image)):
                lst1.append(image[j][i])
            lst_final.append(lst1)
        lst_final = lst_final[::-1]
        return lst_final


def get_average(blurred_image, i, j, r):
    """help for get edges"""
    sum = 0
    n = 0
    for k in range(i - r, i + r + 1):
        for m in range(j - r, j + r + 1):
            if k < 0 or m < 0 or k >= len(blurred_image) or \
                    m >= len(blurred_image[i]):
                sum += blurred_image[i][j]
                n += 1
            else:
                sum += blurred_image[k][m]
                n += 1
    return sum / n


def get_edges(image, blur_size, block_size, c):
    """Which receives a black and white image (two-dimensional list) and two numbers, and returns a new image, with the same dimensions,
Consisting of only two values ​​(black and white) where black pixels mark borders in the image."""
    blurred_image = apply_kernel(image, blur_kernel(blur_size))
    thresholds = copy.deepcopy(blurred_image)
    r = block_size // 2
    res = copy.deepcopy(image)
    for i in range(len(blurred_image)):
        for j in range(len(blurred_image[i])):
            thresholds[i][j] = get_average(blurred_image, i, j, r)
            res[i][j] = BLACK_COLOR if blurred_image[i][j] < thresholds[i][
                j] - c else WHITE_COLOR
    return res


def quantize(image, N):
    """Which receives an image as a two-dimensional list (with a single color channel) and returns an image with the same dimensions, in which the values ​​of
The pixels are calculated according to the formula above."""
    lst_final = []
    for i in range(len(image)):
        lst1 = []
        for j in range(len(image[0])):
            lst1.append(
                round((math.floor((image[i][j] * (N / 255))) * (255 / N))))
        lst_final.append(lst1)
    return lst_final


def quantize_colored_image(image, N):
    """Which receives a color image (3D list) and returns a similar image after quantization to
Shades"""
    lst_final = []
    new_lst = separate_channels(image)
    for i in range(len(new_lst)):
        lst_final.append(quantize(new_lst[i], N))
    return combine_channels(lst_final)


def add_mask(image1, image2, mask):
    """Receives 2 images of identical dimensions and a two-dimensional list whose dimensions match the first dimensions of the images and its values
Moves in the field [1, 0, [and returns a new image"""
    final = copy.deepcopy(image1)
    for i in range(len(image1)):
        for j in range(len(image1[0])):
            if type(image1[0][0]) == list:
                for n in range(3):
                    final[i][j][n] = round((image1[i][j][n] * mask[i][j]) + (
                            image2[i][j][n] * (1 - mask[i][j])))
            else:
                final[i][j] = round((image1[i][j] * mask[i][j]) + (
                        image2[i][j] * (1 - mask[i][j])))
    return final


def resize(image, h, w):
    """Receives an image with a single color channel (two-dimensional list) and two integers, and returns a new image in size
width_new X height_new so that the value of each pixel in the reflected image is calculated according to its relative position in the original image."""
    lst_final = []
    for i in range(h):
        lst = []
        for j in range(w):
            row_index = i * (len(image) - 1) / (h - 1)
            col_index = j * ((len(image[0])) - 1) / (w - 1)
            lst.append(bilinear_interpolation(image, row_index, col_index))
        lst_final.append(lst)
    return lst_final


def bilinear_interpolation(image, y, x):
    """Which receives a single-color channel image (two-dimensional list) and the pixel coordinates of the target image as they "fall"
In the source image (y the coordinate along the image, i.e. in rows and x across the image, i.e. in columns (and returns the value
Same pixel) integer between 0 and 255"""
    new_x = x - math.floor(x)
    new_y = y - math.floor(y)
    a = image[math.floor(y)][math.floor(x)]
    b = image[math.ceil(y)][math.floor(x)]
    c = image[math.floor(y)][math.ceil(x)]
    d = image[math.ceil(y)][math.ceil(x)]
    res = a * (1 - new_x) * (1 - new_y) + b * new_y * (
            1 - new_x) + c * new_x * (
                  1 - new_y) + d * new_x * new_y
    return round(res)


def convert_mat_to_float(mat):
    new_mat = copy.deepcopy(mat)
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            new_mat[i][j] = mat[i][j] / WHITE_COLOR
    return new_mat


def cartoonify(image, blur_size, th_block_size, th_c, quant_num_shades):
    """We will use all the functions we have implemented so far to write a
    program that receives a color image as input and returns the image with an effect"""
    image_edges = get_edges(RGB2grayscale(image), blur_size, th_block_size,
                            th_c)
    new_mask = convert_mat_to_float(image_edges)
    image_quntiz = quantize_colored_image(image, quant_num_shades)
    image_combined = combine_channels([image_edges] * 3)
    return add_mask(image_quntiz, image_combined, new_mask)


if __name__ == '__main__':
    if (len(sys.argv) < 8):
        pass
    img_source = sys.argv[1]
    cartoon_dest = sys.argv[2]
    max_im_size = int(sys.argv[3])
    blur_size = int(sys.argv[4])
    th_block_size = int(sys.argv[5])
    th_c = float(sys.argv[6])
    quant_num_shades = int(sys.argv[7])
    image = load_image(img_source)
    separate_images = separate_channels(image)
    for img in range(len(separate_images)):
        separate_images[img] = resize(separate_images[img], int(max_im_size),
                                      int(max_im_size))
    new_image = cartoonify(combine_channels(separate_images), blur_size,
                           int(th_block_size), th_c,
                           int(quant_num_shades))
    save_image(new_image, cartoon_dest)

# ex5_helper.show_imagemage(cartoonify(ex5_helper.load_image('ziggy.jpg'),5 ,13, 11, 8))
