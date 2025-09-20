from PIL import Image

# Load your image
image_path = r"D:\Python\baca9cbc-79ea-4ab4-b761-d1e42304a263.png"  # Raw string to avoid issues
original_image = Image.open(image_path)

# Set 4K resolution width
target_width = 3840

# Maintain aspect ratio
aspect_ratio = original_image.width / original_image.height
target_height = int(target_width / aspect_ratio)

# Resize using high-quality resampling
resized_image = original_image.resize((target_width, target_height), Image.LANCZOS)

# Save the resized image
resized_image.save("D:/Python/your_image_4k.png")  # Output path

print("Image successfully resized to 4K!")
