# extractpdfimages.py

**PDF Image Extractor Script Analysis**

This Python script utilizes the `pypdf` library to extract images from a given PDF file. Here's a breakdown of what the script does:

### Importing the Necessary Library

The script starts by importing the `pypdf` library, which is used for working with PDF files.

### Specifying the PDF File to Process

The script specifies the filename of the PDF file to be processed, which is stored in the `PDF_FILENAME` variable.

### Initializing the PDF Reader and Image Counter

The script initializes a `PdfReader` object to read the PDF file using the `pypdf.PdfReader()` constructor. It also initializes a counter `image_num` to keep track of the image number.

### Iterating Over Each Page in the PDF File

The script iterates over each page in the PDF file using the `enumerate()` function, which returns both the index and value of each page.

### Processing Images on Each Page

For