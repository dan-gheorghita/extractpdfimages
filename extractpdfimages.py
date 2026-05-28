```python
# Import the necessary library for working with PDF files
import pypdf

# Specify the filename of the PDF file to be processed
PDF_FILENAME = 'Recursion_Chapter1.pdf'

# Initialize a PdfReader object to read the PDF file
reader = pypdf.PdfReader(PDF_FILENAME)

# Initialize a counter to keep track of the image number
image_num = 0

# Iterate over each page in the PDF file
for i, page in enumerate(reader.pages):
    # Print a message indicating the current page being processed and the number of images found
    print(f'Reading page {i+1} - {len(page.images)} images found...')

    # Try to process the images on the current page
    try:
        # Iterate over each image on the current page
        for image in page.images:
            # Open a binary file to write the image data
            with open(f'{image_num}_page{i+1}_{image.name}', 'wb') as file:
                # Write the image data to the file
                file.write(image.data)
            # Print a message indicating that the image has been written successfully
            print(f'Wrote {image_num}_page{i+1}_{image.name}...')
            # Increment the image number counter
            image_num += 1
    # Catch any exceptions that occur during the processing of the images
    except Exception as exc:
        # Print a message indicating that the page has been skipped due to an error
        print(f'Skipped page {i+1} due to error: {exc}')
```