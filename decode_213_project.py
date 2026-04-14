# Configuration

from PIL import Image

CHARS_IN_A_ROW = 8
MAX_CHARS_IN_MSG = 20


try:
    im = Image.open("output.png")
    rgb_im = im.convert('RGB')
except:
    print("ERROR: could not find output.png")
    exit()


# 1. FIND STARTING POINT & BLOCK SIZE (Same as your original logic)
block_size = 0
upper_pixel_row = 0
left_pixel_col = 0
detected = False


for i in range(rgb_im.height):
    for j in range(rgb_im.width):
        r, g, b = rgb_im.getpixel((j, i))
        # Look for the Red Start Marker
        if r > 200 and g < 100 and b < 100:
            if not detected:
                upper_pixel_row = i
                left_pixel_col = j
                detected = True
            block_size += 1
        elif detected:
            break
    if detected: break


# 2. DECODE USING FULL RGB SPECTRUM
decoded = ""
msg_width = left_pixel_col + (block_size * CHARS_IN_A_ROW)


for i in range(upper_pixel_row, rgb_im.height, block_size):
    mid_i = i + int(block_size / 2)
    for j in range(left_pixel_col, msg_width, block_size):
        mid_j = j + int(block_size / 2)
       
        if mid_i < rgb_im.height and mid_j < rgb_im.width:
            r, g, b = rgb_im.getpixel((mid_j, mid_i))
           
            # If the block is NOT white (data exists), the 'b' value IS the letter
            if not (r > 250 and g > 250 and b > 250):
                decoded += chr(b)


print("Decoded Message:", decoded)

