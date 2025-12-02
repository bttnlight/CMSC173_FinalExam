import kagglehub
import shutil
import os

# 1. Download dataset
download_path = kagglehub.dataset_download("maharshipandya/-spotify-tracks-dataset")
print("Downloaded to:", download_path)

# 2. Your project root (where the script is)
project_root = os.getcwd()
print("Project root:", project_root)

# 3. Copy all files to project root
for filename in os.listdir(download_path):
    src = os.path.join(download_path, filename)
    dst = os.path.join(project_root, filename)
    
    if os.path.isfile(src):
        shutil.copy(src, dst)
        print(f"Copied: {filename}")

print("Done! Files are now in your project folder.")
