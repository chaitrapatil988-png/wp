import os
from PIL import Image

def convert_to_webp(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            ext = file.lower()
            if ext.endswith('.png') or ext.endswith('.jpg') or ext.endswith('.jpeg'):
                old_path = os.path.join(root, file)
                new_file = os.path.splitext(file)[0] + '.webp'
                new_path = os.path.join(root, new_file)
                
                try:
                    with Image.open(old_path) as img:
                        img.save(new_path, 'WEBP')
                    print(f"Converted: {file} -> {new_file}")
                    os.remove(old_path)
                except Exception as e:
                    print(f"Failed to convert {file}: {e}")

if __name__ == '__main__':
    convert_to_webp(r'c:\Users\patil\Desktop\social\assets\images')
