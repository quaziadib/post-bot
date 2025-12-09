import argparse
import base64
import os
import io
import cv2
import numpy as np
import fitz  # PyMuPDF
from dotenv import load_dotenv
from mistralai import Mistral
from PIL import Image
import re

load_dotenv()


def image_to_base64(image_array):
    """Convert numpy image array to base64 string."""
    try:
        # Convert numpy array to PIL Image
        if len(image_array.shape) == 3:
            image = Image.fromarray(cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB))
        else:
            image = Image.fromarray(image_array)
        
        # Save to bytes buffer
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        buffer.seek(0)
        image_bytes = buffer.getvalue()
        
        return base64.b64encode(image_bytes).decode('utf-8')
    except Exception as e:
        raise ValueError(f"Failed to process image: {e}")


def detect_dual_page(image):
    """Detect if image contains two pages side by side."""
    height, width = image.shape[:2]
    
    # Convert to grayscale if needed
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Simple but effective method: check aspect ratio and content distribution
    aspect_ratio = width / height
    
    # If aspect ratio suggests it might be dual page (wider than normal)
    if aspect_ratio > 1.3:
        # Check content distribution
        left_half = gray[:, :width//2]
        right_half = gray[:, width//2:]
        
        # Calculate content density in each half
        left_content = np.sum(left_half < 240) / (left_half.shape[0] * left_half.shape[1])
        right_content = np.sum(right_half < 240) / (right_half.shape[0] * right_half.shape[1])
        
        # If both halves have significant and balanced content, likely dual page
        if left_content > 0.08 and right_content > 0.08:
            content_ratio = min(left_content, right_content) / max(left_content, right_content)
            return content_ratio > 0.4  # Content is reasonably balanced
    
    return False


def split_dual_page(image):
    """Split a dual-page image into two separate pages."""
    height, width = image.shape[:2]
    
    # Simple split at the middle
    left_page = image[:, :width//2]
    right_page = image[:, width//2:]
    
    return [left_page, right_page]


def extract_pdf_pages(pdf_path, start_page=None, end_page=None):
    """Extract pages from PDF as images with minimal processing."""
    doc = fitz.open(pdf_path)
    pages = []
    
    total_pages = len(doc)
    start = start_page - 1 if start_page else 0
    end = end_page if end_page else total_pages
    
    start = max(0, start)
    end = min(total_pages, end)
    
    for page_num in range(start, end):
        page = doc[page_num]
        # Render page as image with standard DPI - don't over-enhance
        mat = fitz.Matrix(1.5, 1.5)  # 1.5x zoom - good balance
        pix = page.get_pixmap(matrix=mat, alpha=False)  # No alpha channel
        img_data = pix.tobytes("png")
        
        # Convert to numpy array
        nparr = np.frombuffer(img_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        pages.append((page_num + 1, image))
    
    doc.close()
    return pages


def process_ocr(image_array):
    """Process OCR using Mistral API."""
    api_key = os.getenv('MISTRAL_API_KEY')
    if not api_key:
        raise ValueError("MISTRAL_API_KEY environment variable not set")

    client = Mistral(api_key=api_key)
    base64_image = image_to_base64(image_array)

    ocr_response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "image_url",
            "image_url": f"data:image/png;base64,{base64_image}"
        },
        include_image_base64=False
    )
    return ocr_response


def enhance_footnote_detection(markdown_text):
    """Post-process markdown to better identify and format footnotes."""
    if not markdown_text:
        return markdown_text
    
    lines = markdown_text.split('\n')
    processed_lines = []
    footnote_section = []
    in_footnote_area = False
    
    for i, line in enumerate(lines):
        line = line.strip()
        
        # Detect potential footnote patterns
        footnote_patterns = [
            r'^\d+\s+',  # Lines starting with numbers
            r'^\[\^\d+\]',  # Markdown footnote format
            r'^[a-z]\)\s+',  # Lines starting with lowercase letter and parenthesis
            r'^\*\s+',  # Lines starting with asterisk
            r'^†\s+',  # Lines starting with dagger
            r'^‡\s+',  # Lines starting with double dagger
        ]
        
        is_footnote = any(re.match(pattern, line) for pattern in footnote_patterns)
        
        # Check if we're in a footnote area (small text at bottom)
        if is_footnote or (in_footnote_area and line and not line.startswith('#')):
            if not in_footnote_area:
                # Start footnote section
                footnote_section.append("\n**Footnotes:**\n")
                in_footnote_area = True
            footnote_section.append(line)
        else:
            if in_footnote_area and line:
                # End footnote section
                in_footnote_area = False
            processed_lines.append(line)
    
    # Combine main content with footnotes
    result = '\n'.join(processed_lines)
    if footnote_section:
        result += '\n' + '\n'.join(footnote_section)
    
    return result


def main():
    parser = argparse.ArgumentParser(description="OCR with enhanced footnote detection")
    parser.add_argument('input_path', help='Path to the input file (image or PDF)')
    parser.add_argument('--start-page', type=int, help='Starting page number for PDF (1-based)')
    parser.add_argument('--end-page', type=int, help='Ending page number for PDF (1-based)')
    parser.add_argument('--output', '-o', help='Output markdown file path')
    parser.add_argument('--save-images', action='store_true', help='Save processed images for debugging')
    
    args = parser.parse_args()
    
    try:
        input_path = args.input_path
        file_ext = os.path.splitext(input_path)[1].lower()
        
        if file_ext == '.pdf':
            print("Processing PDF...")
            pdf_pages = extract_pdf_pages(input_path, args.start_page, args.end_page)
            
            all_results = []
            for page_num, image in pdf_pages:
                print(f"Processing PDF page {page_num}...")
                
                # Check for dual page
                if detect_dual_page(image):
                    print(f"  Dual page detected on page {page_num}, splitting...")
                    split_pages = split_dual_page(image)
                    
                    for j, split_page in enumerate(split_pages):
                        print(f"  Processing split page {page_num}.{j+1}...")
                        
                        # Save processed image if requested
                        if args.save_images:
                            img_filename = f"page_{page_num}_{j+1}_processed.png"
                            cv2.imwrite(img_filename, split_page)
                            print(f"    Saved processed image: {img_filename}")
                        
                        response = process_ocr(split_page)
                        
                        markdown_content = f"# Page {page_num}.{j+1}\n\n"
                        for ocr_page in response.pages:
                            # Enhance footnote detection in the text
                            enhanced_text = enhance_footnote_detection(ocr_page.markdown)
                            markdown_content += enhanced_text + "\n\n"
                        
                        # Add single line separator
                        markdown_content += "---\n"
                        
                        all_results.append(markdown_content.strip())
                else:
                    print(f"  Single page detected on page {page_num}...")
                    
                    # Save processed image if requested
                    if args.save_images:
                        img_filename = f"page_{page_num}_processed.png"
                        cv2.imwrite(img_filename, image)
                        print(f"    Saved processed image: {img_filename}")
                    
                    response = process_ocr(image)
                    
                    markdown_content = f"# Page {page_num}\n\n"
                    for ocr_page in response.pages:
                        # Enhance footnote detection in the text
                        enhanced_text = enhance_footnote_detection(ocr_page.markdown)
                        markdown_content += enhanced_text + "\n\n"
                    
                    # Add single line separator
                    markdown_content += "---\n"
                    
                    all_results.append(markdown_content.strip())
            
            # Combine all results
            final_content = "\n\n".join(all_results)
            
        else:
            # Process as single image
            print("Processing image...")
            image = cv2.imread(input_path)
            if image is None:
                raise ValueError(f"Could not load image: {input_path}")
            
            # Check for dual page
            if detect_dual_page(image):
                print("Dual page detected, splitting...")
                pages = split_dual_page(image)
            else:
                pages = [image]
            
            results = []
            for i, page in enumerate(pages):
                print(f"Processing page {i+1}...")
                
                # Save processed image if requested
                if args.save_images:
                    img_filename = f"image_page_{i+1}_processed.png"
                    cv2.imwrite(img_filename, page)
                    print(f"  Saved processed image: {img_filename}")
                
                # Perform OCR
                response = process_ocr(page)
                
                # Collect markdown content
                markdown_content = ""
                for ocr_page in response.pages:
                    # Enhance footnote detection in the text
                    enhanced_text = enhance_footnote_detection(ocr_page.markdown)
                    markdown_content += enhanced_text + "\n\n"
                
                # Add single line separator
                markdown_content += "---\n"
                results.append(markdown_content.strip())
            
            final_content = "\n\n".join(results)
        
        # Generate output filename
        if args.output:
            output_file = args.output
        else:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_file = f"{base_name}_footnote_enhanced_ocr.md"
        
        # Save to markdown file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_content)
        
        print(f"\nOCR results with enhanced footnote detection saved to: {output_file}")
        print(f"Total content length: {len(final_content)} characters")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()