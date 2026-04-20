import PyPDF2

# Read TXT file
def read_txt(file):
    text = file.read().decode("utf-8")
    return text


# Read PDF file
def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text
