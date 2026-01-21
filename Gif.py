import os
import imageio.v3 as iio

# Get the directory where your script is located
script_dir = r'C:\Users\LENOVO\Desktop\python'

# Create full paths to your images
filenames = [
    os.path.join(script_dir, 'im1.jpg'),
    os.path.join(script_dir, 'im2.jpg')
]

print("Looking for images at:")
for f in filenames:
    print(f"  {f}")

images = []
for filename in filenames:
    if os.path.exists(filename):
        print(f"Found: {filename}")
        images.append(iio.imread(filename))
    else:
        print(f"ERROR: File not found: {filename}")
        print(f"Please make sure {os.path.basename(filename)} is in the same folder as this script")

if len(images) == 2:
    output_path = os.path.join(script_dir, 'team.gif')
    iio.imwrite(output_path, images, duration=500, loop=0)
    print(f"\n✓ Success! GIF created at: {output_path}")
else:
    print("\n✗ Could not create GIF. Check the errors above.")