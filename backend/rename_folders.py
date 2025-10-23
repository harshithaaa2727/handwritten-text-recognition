import os
import re

def rename_folders(data_dir):
    for folder in os.listdir(data_dir):
        old_path = os.path.join(data_dir, folder)
        if os.path.isdir(old_path):
            clean_name = re.sub(r'^caps', '', folder, flags=re.IGNORECASE)
            clean_name = re.sub(r'\d+', '', clean_name)
            clean_name = clean_name.strip()
            if clean_name:
                new_name = clean_name[0].upper()
                new_path = os.path.join(data_dir, new_name)
                if not os.path.exists(new_path):
                    os.rename(old_path, new_path)
                    print(f'Renamed "{folder}" to "{new_name}"')
                else:
                    print(f'Skipped renaming "{folder}" to "{new_name}": folder exists')

# Example usage
rename_folders('data/train')
rename_folders('data/test')
