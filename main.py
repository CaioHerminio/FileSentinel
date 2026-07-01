import os
import shutil
import time
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

folder = input("Type the folder location: ")
WATCH_FOLDER = os.path.expanduser(folder)

FILE_DESTS = {
    '.pdf': "PDFs",
    '.jpg': "IMAGES",
    '.jpeg': "IMAGES",
    '.png': "IMAGES",
    '.txt': "TXT",
    '.exe': "PROGRAMS",
    '.mp3': "MUSIC",
    '.mp4': "VIDEOS",
    '.mov': "VIDEOS",
    '.obj': "3D",
    '.psd': "PHOTOSHOP"
}

class FileMoverHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        filepath = event.src_path
        ext = os.path.splitext(filepath)[1].lower()
        dest_folder = FILE_DESTS.get(ext, 'Others')
        full_dest = os.path.join(WATCH_FOLDER, dest_folder)
        os.makedirs(full_dest, exist_ok=True)

        time.sleep(1)

        move_to = os.path.join(full_dest, os.path.basename(filepath))
        try:
            shutil.move(filepath, move_to)
            print(f"Moved: {filepath} → {move_to}")
        except (shutil.Error, PermissionError) as e:
            print(f"Failed to move {filepath}: {e}")

if __name__ == "__main__":
    print(f"👀 Watching folder: {WATCH_FOLDER}")
    event_handler = FileMoverHandler()
    observer = Observer()
    observer.schedule(event_handler, path=WATCH_FOLDER, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n🛑 Stopped watching.")

    observer.join()
