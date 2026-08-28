import sys

def main():
    if len(sys.argv) == 1:
         print("Please provide a repository path")
         return 
    
    repository_path = sys.argv[1]

    print("Repository to analyze: ", repository_path)

    

