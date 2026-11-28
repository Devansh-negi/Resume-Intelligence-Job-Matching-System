from src.document import extract_text, clean_text
from src.skills import extract_skills

file_path = input("Enter the resume file path: ").strip().strip('"')

try:
    # Extract text from the resume
    text = extract_text(file_path)

    # Clean and normalize the extracted text
    text = clean_text(text)

    print("\n--- Cleaned Resume Text ---\n")
    print(text)

    # Keep the existing basic skill extraction for now
    skills = extract_skills(text)

    print("\n--- Extracted Skills ---")
    print(skills)

except (FileNotFoundError, ValueError) as error:
    print(f"Error: {error}")