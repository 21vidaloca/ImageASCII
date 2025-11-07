from PIL import Image

ASCII_CHARS = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,^`'. "

RESET_COLOR = "\033[0m"

def get_ansi_color_code(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

def resize_image(image, new_width=100):
    (original_width, original_height) = image.size
    aspect_ratio = original_height / float(original_width)
    new_height = int(aspect_ratio * new_width * 0.55) 
    
    resized_image = image.resize((new_width, new_height))
    return resized_image

def get_pixel_data(image):
    pixels = image.getdata()
    pixel_data = []
    
    for r, g, b in pixels:
        brightness = int(0.299 * r + 0.587 * g + 0.114 * b)
        pixel_data.append((r, g, b, brightness))
    
    return pixel_data

image = Image.open("images/daisy/5547758_eea9edfd54_n.jpg")
DETAIL_WIDTH = 120 
resized_image = resize_image(image, new_width=DETAIL_WIDTH)
pixel_data = get_pixel_data(resized_image)
img_width = resized_image.width
colored_lines = []
current_line = []
char_count = 0
total_pixels = len(pixel_data)
for i, (r, g, b, brightness) in enumerate(pixel_data):
    
    char_index = (brightness * (len(ASCII_CHARS) - 1)) // 255
    ascii_char = ASCII_CHARS[char_index]
    
    color_code = get_ansi_color_code(r, g, b)
    
    current_line.append(color_code + ascii_char)
    char_count += 1
    
    if char_count % img_width == 0 or (i + 1) == total_pixels:
        colored_lines.append("".join(current_line) + RESET_COLOR)
        current_line = []

colored_ascii_art = "\n".join(colored_lines)

print("\n" + colored_ascii_art)
print(RESET_COLOR) 