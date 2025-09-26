# Advanced OCR Tool with Mistral API

A Python-based OCR tool that processes images and PDFs using Mistral's OCR API, with advanced features for handling dual-page layouts, table rotation correction, and enhanced image processing.

## Features

- **Basic OCR**: Process single images and extract text as markdown
- **PDF Support**: Extract and process pages from PDF files with high-quality rendering
- **Dual-Page Detection**: Automatically detect and split pages that contain two pages side-by-side
- **Table Rotation Correction**: Detect and correct rotated tables/content for better OCR accuracy
- **Page Range Selection**: Process specific page ranges from PDF files
- **Enhanced Image Processing**: Advanced preprocessing with quality enhancement filters
- **Text Cleaning**: Automatic text formatting and error correction
- **Quality Modes**: Choose between fast, balanced, and high-quality processing
- **Markdown Output**: Save OCR results as formatted markdown files

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your Mistral API key in a `.env` file:
```
MISTRAL_API_KEY=your_api_key_here
```

## Usage

### Basic Image OCR
```bash
python ocr_script.py image.png
```

### Advanced PDF OCR
```bash
# Process entire PDF
python advanced_ocr.py document.pdf

# Process specific page range with image saving
python advanced_ocr.py document.pdf --start-page 5 --end-page 10 --save-images

# Specify custom output file
python advanced_ocr.py document.pdf --output results.md
```

### Enhanced OCR (Recommended)
```bash
# High-quality processing with all enhancements
python enhanced_ocr.py document.pdf --quality high --save-images

# Fast processing for quick results
python enhanced_ocr.py document.pdf --quality fast

# Process specific pages with balanced quality
python enhanced_ocr.py document.pdf --start-page 10 --end-page 15 --quality balanced
```

## Command Line Arguments

### enhanced_ocr.py (Recommended)
- `input_path`: Path to input file (image or PDF)
- `--start-page`: Starting page number for PDF processing (1-based)
- `--end-page`: Ending page number for PDF processing (1-based)
- `--output`, `-o`: Custom output markdown file path
- `--save-images`: Save processed images for debugging
- `--quality`: Processing quality level (fast/balanced/high)

### advanced_ocr.py
- `input_path`: Path to input file (image or PDF)
- `--start-page`: Starting page number for PDF processing (1-based)
- `--end-page`: Ending page number for PDF processing (1-based)
- `--output`, `-o`: Custom output markdown file path
- `--save-images`: Save processed images for debugging

### ocr_script.py (Basic version)
- `image_path`: Path to the image file

## How It Works

### Enhanced Image Processing (enhanced_ocr.py)
- **Quality Enhancement**: Contrast and sharpness adjustment, noise reduction
- **Advanced Preprocessing**: CLAHE histogram equalization, morphological operations
- **Multi-level Processing**: Fast/balanced/high quality modes for different use cases

### Improved Dual-Page Detection
The tool uses multiple computer vision techniques:
- **Vertical Line Detection**: Enhanced edge detection with better thresholds
- **Content Density Analysis**: Balanced analysis of left and right halves
- **Symmetry Analysis**: Pattern correlation between page halves
- **Aspect Ratio Check**: Identifies wider-than-normal pages
- **Smart Splitting**: Finds optimal split points using content projection

### Advanced Table Rotation Correction
- **Multi-angle Analysis**: Uses histogram-based angle detection
- **Peak Detection**: Identifies dominant orientations from multiple lines
- **Conservative Rotation**: Only applies rotation when confident
- **Quality Preservation**: Uses high-quality interpolation methods

### PDF Processing
- **High-Resolution Extraction**: 3x zoom for enhanced quality
- **Page Range Support**: Efficient processing of specific page ranges
- **Quality-Based Processing**: Adjustable enhancement levels
- **Maintains Structure**: Preserves page numbering and formatting

### Text Cleaning and Formatting
- **OCR Error Correction**: Fixes common recognition mistakes
- **Word Boundary Repair**: Rejoins broken words across lines
- **Table Formatting**: Cleans up table structure and alignment
- **Whitespace Normalization**: Removes excessive spacing

## Output Format

The tool generates markdown files with:
- Page headers for multi-page documents
- Properly formatted text extraction
- Page separators (`---`) between different pages
- UTF-8 encoding for international characters

## Dependencies

- `mistralai`: Mistral AI SDK for OCR processing
- `PyMuPDF`: PDF processing and page extraction
- `opencv-python`: Computer vision for image processing
- `numpy`: Numerical operations
- `Pillow`: Image handling and conversion
- `python-dotenv`: Environment variable management

## Error Handling

The tool includes comprehensive error handling for:
- Invalid file paths
- Unsupported file formats
- API connection issues
- Image processing errors
- PDF corruption or access issues

## Examples

### Processing a scanned book PDF with dual pages:
```bash
python advanced_ocr.py scanned_book.pdf --start-page 10 --end-page 20
```

### Processing a single image with potential rotation issues:
```bash
python advanced_ocr.py rotated_table.png --output table_data.md
```

## Notes

- The tool automatically detects file type based on extension
- PDF processing may take longer due to page extraction and processing
- High-resolution images provide better OCR accuracy
- The tool preserves original aspect ratios during rotation correction