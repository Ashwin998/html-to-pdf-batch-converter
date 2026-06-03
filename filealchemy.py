import os
import pdfkit
from bs4 import BeautifulSoup
from tqdm import tqdm

def convert_html_to_pdf(modified_html_file, pdf_folder):
    """Convert modified HTML file to PDF."""
    if not os.path.exists(pdf_folder):
        os.makedirs(pdf_folder)
    
    # Remove unwanted characters after '_' and convert to PDF
    base_name = os.path.basename(modified_html_file).replace('_modified', '').split('_')[0]
    output_pdf_file = os.path.join(pdf_folder, f"{base_name}.pdf")
    
    try:
        pdfkit.from_file(modified_html_file, output_pdf_file)
        print(f"PDF successfully generated: {output_pdf_file}")
    except Exception as e:
        print(f"Error converting HTML to PDF: {e}")

def find_and_replace_text(html_file, old_text, new_text, html_folder, pdf_folder):
    """Find and replace text in HTML file, save modified HTML and convert to PDF."""
    with open(html_file, 'r', encoding='utf-8') as file:
        content = file.read()

    soup = BeautifulSoup(content, 'html.parser')
    for tag in soup.find_all(string=True):
        if old_text in tag:
            tag.replace_with(tag.replace(old_text, new_text))

    # Save modified HTML file in 'HTML' folder inside 'Result'
    modified_filename = os.path.basename(html_file).replace('.html', '_modified.html')
    modified_file_path = os.path.join(html_folder, modified_filename)
    
    with open(modified_file_path, 'w', encoding='utf-8') as file:
        file.write(str(soup))
    
    # Convert modified HTML file to PDF and save in 'PDF' folder inside 'Result'
    convert_html_to_pdf(modified_file_path, pdf_folder)

def process_folder(folder_path, old_text=None, new_text=None):
    """Find and replace text in all HTML files, save them in HTML folder, and convert to PDF in PDF folder."""
    result_folder = os.path.join(folder_path, "Result")
    
    if not os.path.exists(result_folder):
        os.makedirs(result_folder)

    html_folder = os.path.join(result_folder, "HTML")
    if not os.path.exists(html_folder):
        os.makedirs(html_folder)

    pdf_folder = os.path.join(result_folder, "PDF")
    if not os.path.exists(pdf_folder):
        os.makedirs(pdf_folder)

    files_to_process = [f for f in os.listdir(folder_path) if f.endswith('.html')]
    
    for filename in tqdm(files_to_process, desc="Processing", ncols=100):
        file_path = os.path.join(folder_path, filename)
        find_and_replace_text(file_path, old_text, new_text, html_folder, pdf_folder)

def main():
    print("\n==============================================")
    print("        FileAlchemy Converter Ver 1.0 by Ashwin")
    print("==============================================")

    while True:
        print("\nMenu:")
        print("1. Find and Replace Text in HTML files and Convert to PDF")
        print("2. Exit")
        choice = input("\nEnter your choice (1/2): ")

        if choice == '1':
            folder_path = input("\nEnter the path to the folder containing HTML files: ")
            old_text = input("Enter the text to find: ")
            new_text = input("Enter the text to replace with: ")

            if os.path.isdir(folder_path):
                process_folder(folder_path, old_text, new_text)
            else:
                print("Invalid folder path. Please provide a valid directory path.")
        elif choice == '2':
            print("\nExiting the program. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a valid option.")

if __name__ == "__main__":
    main()