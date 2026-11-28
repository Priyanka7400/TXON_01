import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY"),
)

SYSTEM_PROMPT = (
    "You are an expert text summarizer. Summarize the provided text into exactly "
    "3 clear, concise bullet points highlighting the key takeaways."
)

def summarize_text(text: str) -> str:
    """Sends input text to Groq API and retrieves a 3-bullet point summary."""
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Summarize the following text:\n\n{text}"}
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()

def read_file(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().strip()

def save_summary(output_path: str, summary: str):
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(summary)

def main():
    print("=== TXON_01: Basic Text Summarizer API ===")
    print("1. Enter text manually via console")
    print("2. Load text from a local .txt file")
    choice = input("Select input mode (1 or 2): ").strip()

    if choice == "1":
        print("\nEnter/Paste text (Ctrl+Z then Enter on Windows to finish):")
        lines = []
        while True:
            try:
                lines.append(input())
            except EOFError:
                break
        input_text = "\n".join(lines).strip()
    elif choice == "2":
        filepath = input("Enter path to .txt file (e.g., input.txt): ").strip()
        if not os.path.exists(filepath):
            print(f"File '{filepath}' not found.")
            return
        input_text = read_file(filepath)
    else:
        print("Invalid choice.")
        return

    if not input_text:
        print("No text provided.")
        return

    summary = summarize_text(input_text)
    print("\n--- 3-Bullet Summary ---\n" + summary)

    if input("\nSave to output.txt? (y/n): ").strip().lower() == "y":
        save_summary("output.txt", summary)
        print("Saved to output.txt!")

if __name__ == "__main__":
    main()
