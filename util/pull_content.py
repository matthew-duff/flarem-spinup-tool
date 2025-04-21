import requests
import os
from pathlib import Path
import re
from urllib.parse import urlparse

def sanitize_filename(name):
    """Remove potentially invalid characters for filenames."""
    # Remove https://www.reddit.com/r/
    name = re.sub(r'^https?://(?:www\.)?reddit\.com/r/', '', name)
    # Replace slashes with underscores
    name = name.replace('/', '_')
    # Remove characters that are not alphanumeric, underscore, or hyphen
    name = re.sub(r'[^\w\-]', '', name)
    # Truncate if too long (optional, but good practice)
    return name[:150] # Limit filename length

def main():
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    input_file = project_root / "content" / "reddit.txt"
    output_dir = project_root / "content" / "reddit_posts"

    # Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)

    # Check if input file exists
    if not input_file.exists():
        print(f"Error: Input file not found at {input_file}")
        return

    print(f"Reading URLs from: {input_file}")
    print(f"Saving markdown files to: {output_dir}")

    with open(input_file, 'r') as f:
        urls = f.readlines()

    for url in urls:
        fetch_url = url.strip()
        if not fetch_url:
            continue

        print(f"\nProcessing: {fetch_url}")

        # Extract original URL for filename generation
        original_url_match = re.match(r'https://r\.jina\.ai/(.*)', fetch_url)
        if not original_url_match:
            print(f"  Skipping invalid URL format: {fetch_url}")
            continue
        original_url = original_url_match.group(1)

        # Create filename from original URL
        filename_base = sanitize_filename(original_url)
        output_filename = output_dir / f"{filename_base}.md"

        try:
            response = requests.get(fetch_url, headers={'Accept': 'text/markdown'})
            response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)

            # Save content to markdown file
            with open(output_filename, 'w', encoding='utf-8') as md_file:
                md_file.write(response.text)
            print(f"  Successfully saved to: {output_filename}")

        except requests.exceptions.RequestException as e:
            print(f"  Error fetching {fetch_url}: {e}")
        except Exception as e:
            print(f"  Error processing {fetch_url}: {e}")

    print("\nFinished processing all URLs.")

if __name__ == "__main__":
    main()
