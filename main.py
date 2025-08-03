import os
import ollama
from collections import Counter

def find_files_with_keyword(directory, keyword):
    """Finds all files in a directory and its subdirectories that contain a specific keyword."""
    found_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".txt"):
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8") as f:
                    if keyword in f.read():
                        found_files.append(file_path)
    return found_files

def extract_topics_from_file(file_path):
    """Extracts legal topics from a file using Ollama."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"Extract the main legal topics from this document. List them as a comma-separated list: {content}",
            }
        ],
    )
    return [topic.strip() for topic in response["message"]["content"].split(",")]

def find_common_topics(files):
    """Finds the most common topics from a list of files."""
    all_topics = []
    for file in files:
        all_topics.extend(extract_topics_from_file(file))
    return [topic for topic, _ in Counter(all_topics).most_common(3)]

def main():
    """Main function to run the legal analysis."""
    directory = input("Enter the path to the directory with legal documents: ")
    keyword = input("Enter the keyword to search for: ")


    # 1. Find files with the initial keyword
    initial_files = find_files_with_keyword(directory, keyword)
    print(f"Found {len(initial_files)} files with the keyword '{keyword}':")
    for file in initial_files:
        print(f"- {file}")

    # 2. Extract and find common topics
    print("\nExtracting topics and finding common themes...")
    common_topics = find_common_topics(initial_files)
    print(f"Most common topics: {', '.join(common_topics)}")

    # 3. Find files with the common topics
    print("\nSearching for files with the common topics...")
    topic_files = {}
    for topic in common_topics:
        topic_files[topic] = find_files_with_keyword(directory, topic)

    for topic, files in topic_files.items():
        print(f"Found {len(files)} files with the topic '{topic}':")
        for file in files:
            print(f"- {file}")

if __name__ == "__main__":
    main()
