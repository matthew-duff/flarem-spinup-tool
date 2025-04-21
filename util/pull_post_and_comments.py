import os
from pathlib import Path
import re
import json
from openai import OpenAI
from dotenv import load_dotenv
import time

# --- OpenAI Client Setup ---
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
if not client.api_key:
    print("Error: OPENAI_API_KEY not found in environment variables or .env file.")
    exit(1)
# ---

def parse_markdown_with_ai(markdown_content, retries=3, delay=5):
    """Parses the markdown content using OpenAI API to extract post and comments."""
    
    prompt = f"""Extract the post title, post body, and a list of comments from the following markdown text obtained from Reddit. Ignore metadata like user links, timestamps, flair, avatars, 'Reply reply', 'X more replies', etc. Focus only on the substantive text content. Provide the output ONLY as a JSON object with the following exact structure:

{{
  "title": "The main title of the post",
  "post_body": "The full text content of the original post",
  "comments": [
    "Full text of the first comment",
    "Full text of the second comment",
    "... and so on for all comments"
  ]
}}

Markdown Content:
```markdown
{markdown_content}
```
"""

    for attempt in range(retries):
        try:
            print(f"    Attempting OpenAI API call (attempt {attempt + 1}/{retries})...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            
            response_content = response.choices[0].message.content
            
            parsed_data = json.loads(response_content)
            
            if not all(k in parsed_data for k in ['title', 'post_body', 'comments']):
                raise ValueError("AI response missing expected keys (title, post_body, comments)")
            if not isinstance(parsed_data['comments'], list):
                raise ValueError("'comments' field in AI response is not a list")
                
            print("    OpenAI API call successful and parsed.")
            return parsed_data['title'], parsed_data['post_body'], parsed_data['comments']
            
        except Exception as e:
            print(f"    Error during OpenAI call or parsing (attempt {attempt + 1}): {e}")
            if attempt < retries - 1:
                print(f"    Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                print("    Max retries reached. Skipping file.")
                raise

    raise Exception("Failed to get valid response from OpenAI after multiple retries.")

def main():
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    input_dir = project_root / "content" / "reddit_posts"
    output_dir = project_root / "content" / "reddit_parsed_ai_json"

    # Create JSON output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Error: Input directory not found at {input_dir}")
        return

    print(f"Processing markdown files in: {input_dir}")
    print(f"Saving AI-parsed JSON output to: {output_dir}")

    processed_count = 0
    error_count = 0

    for md_file in input_dir.glob("*.md"):
        print(f"\n--- Processing File: {md_file.name} ---")
        output_json_file = output_dir / md_file.with_suffix('.json').name
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            title, post_body, comments = parse_markdown_with_ai(content)
            
            # Prepare data structure for JSON
            output_data = {
                "source_file": md_file.name,
                "title": title,
                "post_body": post_body,
                "comments": comments
            }

            # Save the data as a JSON file
            with open(output_json_file, 'w', encoding='utf-8') as jf:
                json.dump(output_data, jf, indent=4, ensure_ascii=False)
            
            print(f"  Successfully parsed with AI and saved to: {output_json_file}")
            print(f"    Comments Found: {len(comments)}")
            processed_count += 1

        except Exception as e:
            if "OpenAI" not in str(e):
                 print(f"  Error processing {md_file.name}: {e}")
            error_count += 1

    print(f"\nFinished processing.")
    print(f"Successfully processed: {processed_count} files")
    print(f"Errors encountered: {error_count} files")

if __name__ == "__main__":
    main()
