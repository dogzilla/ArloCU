import os
import shutil
import platformdirs
import json

# Using platformdirs to determine user-specific config path
config_dir = platformdirs.user_config_dir("arlocu")
old_config_dir = platformdirs.user_config_dir("open-interpreter")

def first_launch_import_check():
    """Check if this is the first launch and potentially import from Open Interpreter."""
    first_launch_marker = os.path.join(config_dir, ".first_launch")
    
    # If config directory doesn't exist, create it
    os.makedirs(config_dir, exist_ok=True)
    
    # If first launch marker exists, do nothing
    if os.path.exists(first_launch_marker):
        return
    
    # Check if old config directory exists
    if os.path.exists(old_config_dir):
        # Prompt user (in a real app, this would be a GUI or CLI prompt)
        print("Detected existing Open Interpreter configuration.")
        print("Would you like to import:")
        print("1. Conversations")
        print("2. Profiles")
        print("3. Both")
        print("4. Neither")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice in ['1', '3']:
            # Import conversations
            old_conversations = os.path.join(old_config_dir, 'conversations')
            new_conversations = os.path.join(config_dir, 'conversations')
            if os.path.exists(old_conversations):
                shutil.copytree(old_conversations, new_conversations, dirs_exist_ok=True)
        
        if choice in ['2', '3']:
            # Import profiles
            old_profiles = os.path.join(old_config_dir, 'profiles')
            new_profiles = os.path.join(config_dir, 'profiles')
            if os.path.exists(old_profiles):
                shutil.copytree(old_profiles, new_profiles, dirs_exist_ok=True)
    
    # Create first launch marker
    with open(first_launch_marker, 'w') as f:
        f.write(str(os.getpid()))

def get_storage_path(subdirectory=None):
    first_launch_import_check()
    
    if subdirectory is None:
        return config_dir
    else:
        path = os.path.join(config_dir, subdirectory)
        os.makedirs(path, exist_ok=True)
        return path
