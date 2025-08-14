# PDF Generator from Images

This project allows you to generate a single PDF file by merging multiple images. It is useful for combining scanned documents, photos, or any image files into a single PDF.

## Features
- Merge multiple images into one PDF
- Simple command-line usage
- Supports JPEG and PNG formats

## Prerequisites
- Python 3.7+
- All dependencies listed in `requirements.txt`

## Installation
1. Clone this repository:
   ```zsh
   git clone https://github.com/bhushan0512/pdf_generator_from_images.git
   cd pdf_generator_from_images
   ```
2. Install dependencies:
   ```zsh
   pip install -r requirements.txt
   ```

## Usage
1. Place your images in the `input/` directory. Example files:
   - `input/aadhar.jpeg`
   - `input/bank.jpeg`
   - `input/pan.jpeg`

2. Run the application:
   ```zsh
   python app.py
   ```

3. The merged PDF will be generated as `documents_merged.pdf` in the project root.

## Customization
- To change the input directory or output filename, modify the relevant variables in `app.py`.

## License
This project is licensed under the MIT License.

## Author
- [bhushan0512](https://github.com/bhushan0512)
