import os

def arrange_files(files, extension):
    
    files_with_ext = [file for file in files if file.endswith(extension)]
    
    if not (os .path.exists('organized_files')):
        os.makedirs('organized_files')
        
    for i, file in enumerate(files_with_ext, start=1):
        print(f"{i}. {file}")
        os.rename(file, os.path.join('organized_files', file)) 
         
        
if __name__ == "__main__":
    files = os.listdir()
    arrange_files(files, '.txt')
