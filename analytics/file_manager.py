import os


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {os.path.basename(self.filename)}")
            return True
        print(f"Error: {os.path.basename(self.filename)} not found. Please download the file from LMS.")
        return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {os.path.basename(folder)}/")
        else:
            print(f"Output folder already exists: {os.path.basename(folder)}/")
