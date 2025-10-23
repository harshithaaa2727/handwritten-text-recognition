import os
import shutil

def merge_caps_folders(data_dir):
    for folder in os.listdir(data_dir):
        if '_caps' in folder.lower():
            caps_path = os.path.join(data_dir, folder)
            clean_label = folder.lower().replace('_caps', '').upper()
            clean_path = os.path.join(data_dir, clean_label)

            if not os.path.exists(clean_path):
                os.makedirs(clean_path)
                print(f'Created folder: {clean_path}')

            # Move all files from caps folder to clean folder
            for filename in os.listdir(caps_path):
                src_file = os.path.join(caps_path, filename)
                dst_file = os.path.join(clean_path, filename)

                # Handle name conflicts by renaming if needed
                if os.path.exists(dst_file):
                    base, ext = os.path.splitext(filename)
                    dst_file = os.path.join(clean_path, f'{base}_dup{ext}')
                shutil.move(src_file, dst_file)
                print(f'Moved {src_file} -> {dst_file}')

            # Remove the empty caps folder
            os.rmdir(caps_path)
            print(f'Removed folder: {caps_path}')

# Run for train and test folders
merge_caps_folders('data/train')
merge_caps_folders('data/test')
