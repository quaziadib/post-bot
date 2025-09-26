import argparse
import base64
import os
import io
import cv2
import numpy as np
import fitz  # PyMuPDF
from dotenv import load_dotenv
from mistralai import Mistral
from PIL import Image, ImageEnhance, ImageFilter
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


def enhance_image_quality(image):
    """Enhance image quality for better OCR results."""
    # Convert to PIL Image for enhancement
    if len(image.shape) == 3:
        pil_image = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    else:
        pil_image = Image.fromarray(image)
    
    # Apply image enhancements
    # 1. Increase contrast
    enhancer = ImageEnhance.Contrast(pil_image)
    pil_image = enhancer.enhance(1.2)
    
    # 2. Increase sharpness
    enhancer = ImageEnhance.Sharpness(pil_image)
    pil_image = enhancer.enhance(1.1)
    
    # 3. Apply slight denoising
    pil_image = pil_image.filter(ImageFilter.MedianFilter(size=3))
    
    # Convert back to numpy array
    enhanced = np.array(pil_image)
    if len(image.shape) == 3:
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_RGB2BGR)
    
    return enhanced


def preprocess_image(image):
    """Advanced image preprocessing for better OCR."""
    # Convert to grayscale if needed
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()
    
    # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)
    
    # Noise reduction
    gray = cv2.medianBlur(gray, 3)
    
    # Morphological operations to clean up text
    kernel = np.ones((1,1), np.uint8)
    gray = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
    
    # Convert back to BGR if original was color
    if len(image.shape) == 3:
        processed = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    else:
        processed = gray
    
    return processed


def improved_dual_page_detection(image):
    """Enhanced dual-page detection using multiple methods."""
    height, width = image.shape[:2]
    
    # Convert to grayscale if needed
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Method 1: Vertical line detection in middle region
    middle_start = width // 3
    middle_end = 2 * width // 3
    middle_region = gray[:, middle_start:middle_end]
    
    # Apply edge detection
    edges = cv2.Canny(middle_region, 50, 150)
    
    # Find vertical lines
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=height//6, 
                           minLineLength=height//3, maxLineGap=height//8)
    
    vertical_line_found = False
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            angle = np.abs(np.arctan2(y2-y1, x2-x1) * 180 / np.pi)
            if 85 <= angle <= 95:  # Nearly vertical line
                vertical_line_found = True
                break
    
    # Method 2: Content density analysis
    left_half = gray[:, :width//2]
    right_half = gray[:, width//2:]
    
    # Calculate content density (non-white pixels)
    left_content = np.sum(left_half < 240) / (left_half.shape[0] * left_half.shape[1])
    right_content = np.sum(right_half < 240) / (right_half.shape[0] * right_half.shape[1])
    
    content_balance = min(left_content, right_content) / max(left_content, right_content) if max(left_content, right_content) > 0 else 0
    
    # Method 3: Symmetry analysis
    # Check for similar patterns on both sides
    left_resized = cv2.resize(left_half, (100, 100))
    right_resized = cv2.resize(cv2.flip(right_half, 1), (100, 100))  # Flip right half
    
    # Calculate correlation
    correlation = cv2.matchTemplate(left_resized, right_resized, cv2.TM_CCOEFF_NORMED)[0][0]
    
    # Decision logic
    dual_page_score = 0
    
    if vertical_line_found:
        dual_page_score += 3
    
    if left_content > 0.05 and right_content > 0.05 and content_balance > 0.3:
        dual_page_score += 2
    
    if correlation > 0.1:  # Some similarity between halves
        dual_page_score += 1
    
    # Additional check: aspect ratio (dual pages are usually wider)
    aspect_ratio = width / height
    if aspect_ratio > 1.4:  # Wider than typical single page
        dual_page_score += 1
    
    return dual_page_score >= 3


def smart_page_split(image):
    """Intelligent page splitting with better boundary detection."""
    height, width = image.shape[:2]
    
    # Convert to grayscale for analysis
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Find the best split point
    middle_region = gray[:, width//3:2*width//3]
    
    # Calculate vertical projection (sum of pixels in each column)
    vertical_projection = np.sum(middle_region < 240, axis=0)
    
    # Find the column with minimum content (likely the split)
    min_content_col = np.argmin(vertical_projection)
    split_point = width//3 + min_content_col
    
    # Ensure split point is reasonable (not too far from center)
    center = width // 2
    if abs(split_point - center) > width // 6:
        split_point = center
    
    # Add some padding to avoid cutting text
    padding = 10
    left_page = image[:, :split_point + padding]
    right_page = image[:, split_point - padding:]
    
    return [left_page, right_page]


def advanced_rotation_correction(image):
    """Advanced rotation detection and correction."""
    # Convert to grayscale if needed
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Apply preprocessing for better line detection
    # Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)
    
    # Apply edge detection with different parameters
    edges = cv2.Canny(blurred, 30, 100, apertureSize=3)
    
    # Detect lines using Hough transform
    lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=max(50, min(gray.shape)//10))
    
    if lines is not None and len(lines) > 5:
        angles = []
        for line in lines[:30]:  # Consider more lines for better accuracy
            if len(line) >= 2:
                rho, theta = line[0], line[1]
            else:
                rho, theta = line[0][0], line[0][1]
            
            angle = theta * 180 / np.pi
            # Convert to -90 to 90 range
            if angle > 90:
                angle = angle - 180
            elif angle < -90:
                angle = angle + 180
            
            angles.append(angle)
        
        if angles:
            # Use histogram to find dominant angles
            angles = np.array(angles)
            
            # Create bins for angle grouping
            hist, bins = np.histogram(angles, bins=72, range=(-90, 90))  # 2.5 degree bins
            
            # Find peaks in histogram
            peak_indices = []
            for i in range(1, len(hist)-1):
                if hist[i] > hist[i-1] and hist[i] > hist[i+1] and hist[i] > 3:
                    peak_indices.append(i)
            
            if peak_indices:
                # Get the most prominent peak
                dominant_peak_idx = peak_indices[np.argmax(hist[peak_indices])]
                dominant_angle = (bins[dominant_peak_idx] + bins[dominant_peak_idx + 1]) / 2
                
                # Only rotate if angle is significant and not close to 0 or 90
                if abs(dominant_angle) > 2 and abs(abs(dominant_angle) - 90) > 2:
                    # Determine rotation needed
                    if abs(dominant_angle) < 45:
                        rotation_angle = -dominant_angle
                    else:
                        rotation_angle = 90 - dominant_angle if dominant_angle > 0 else -90 - dominant_angle
                    
                    # Only apply rotation if it's reasonable (not too extreme)
                    if abs(rotation_angle) < 45:
                        # Rotate the image
                        height, width = image.shape[:2]
                        center = (width // 2, height // 2)
                        rotation_matrix = cv2.getRotationMatrix2D(center, rotation_angle, 1.0)
                        
                        # Calculate new dimensions to avoid cropping
                        cos_angle = abs(rotation_matrix[0, 0])
                        sin_angle = abs(rotation_matrix[0, 1])
                        new_width = int((height * sin_angle) + (width * cos_angle))
                        new_height = int((height * cos_angle) + (width * sin_angle))
                        
                        # Adjust translation
                        rotation_matrix[0, 2] += (new_width / 2) - center[0]
                        rotation_matrix[1, 2] += (new_height / 2) - center[1]
                        
                        rotated = cv2.warpAffine(image, rotation_matrix, (new_width, new_height), 
                                               flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, 
                                               borderValue=(255, 255, 255))
                        return rotated
    
    return image


def extract_pdf_pages(pdf_path, start_page=None, end_page=None):
    """Extract pages from PDF as high-quality images."""
    doc = fitz.open(pdf_path)
    pages = []
    
    total_pages = len(doc)
    start = start_page - 1 if start_page else 0
    end = end_page if end_page else total_pages
    
    start = max(0, start)
    end = min(total_pages, end)
    
    for page_num in range(start, end):
        page = doc[page_num]
        # Render page as image with higher DPI for better OCR
        mat = fitz.Matrix(3.0, 3.0)  # 3x zoom for better quality
        pix = page.get_pixmap(matrix=mat, alpha=False)  # No alpha channel
        img_data = pix.tobytes("png")
        
        # Convert to numpy array
        nparr = np.frombuffer(img_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        pages.append((page_num + 1, image))
    
    doc.close()
    return pages


def clean_ocr_text(text):
    """Clean and format OCR text output."""
    if not text:
        return ""
    
    # Remove excessive whitespace
    text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)
    
    # Fix common OCR errors
    replacements = {
        r'([a-z])([A-Z])': r'\1 \2',  # Add space between lowercase and uppercase
        r'(\d+)([A-Za-z])': r'\1 \2',  # Add space between numbers and letters
        r'([A-Za-z])(\d+)': r'\1 \2',  # Add space between letters and numbers
        r'\s+': ' ',  # Multiple spaces to single space
        r'^\s+': '',  # Remove leading whitespace from lines
        r'\s+$': '',  # Remove trailing whitespace from lines
    }
    
    for pattern, replacement in replacements.items():
        text = re.sub(pattern, replacement, text, flags=re.MULTILINE)
    
    # Fix broken words (common OCR issue)
    # Look for patterns like "word- nextword" and join them
    text = re.sub(r'(\w+)-\s*\n\s*(\w+)', r'\1\2', text)
    
    # Clean up table formatting
    text = re.sub(r'\|\s*\|\s*\|', '| |', text)  # Fix empty table cells
    text = re.sub(r'\|\s*$', '|', text, flags=re.MULTILINE)  # Clean table row endings
    
    return text.strip()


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


def process_single_image(image_path):
    """Process a single image file with enhanced preprocessing."""
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Could not load image: {image_path}")
    
    # Apply image enhancement
    enhanced_image = enhance_image_quality(image)
    
    # Check for dual page
    if improved_dual_page_detection(enhanced_image):
        print("Dual page detected, splitting...")
        pages = smart_page_split(enhanced_image)
    else:
        pages = [enhanced_image]
    
    results = []
    for i, page in enumerate(pages):
        print(f"Processing page {i+1}...")
        
        # Apply preprocessing
        preprocessed_page = preprocess_image(page)
        
        # Correct rotation if needed
        corrected_page = advanced_rotation_correction(preprocessed_page)
        
        # Final enhancement
        final_page = enhance_image_quality(corrected_page)
        
        # Perform OCR
        response = process_ocr(final_page)
        
        # Collect and clean markdown content
        markdown_content = ""
        for ocr_page in response.pages:
            cleaned_text = clean_ocr_text(ocr_page.markdown)
            markdown_content += cleaned_text + "\n\n"
        
        results.append(markdown_content.strip())
    
    return results


def main():
    parser = argparse.ArgumentParser(description="Enhanced OCR with advanced image processing")
    parser.add_argument('input_path', help='Path to the input file (image or PDF)')
    parser.add_argument('--start-page', type=int, help='Starting page number for PDF (1-based)')
    parser.add_argument('--end-page', type=int, help='Ending page number for PDF (1-based)')
    parser.add_argument('--output', '-o', help='Output markdown file path')
    parser.add_argument('--save-images', action='store_true', help='Save processed images for debugging')
    parser.add_argument('--quality', choices=['fast', 'balanced', 'high'], default='balanced',
                       help='Processing quality level (fast/balanced/high)')
    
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
                
                # Apply image enhancement based on quality setting
                if args.quality in ['balanced', 'high']:
                    image = enhance_image_quality(image)
                
                # Check for dual page
                if improved_dual_page_detection(image):
                    print(f"  Dual page detected on page {page_num}, splitting...")
                    split_pages = smart_page_split(image)
                    
                    for j, split_page in enumerate(split_pages):
                        print(f"  Processing split page {page_num}.{j+1}...")
                        
                        # Apply preprocessing
                        if args.quality == 'high':
                            split_page = preprocess_image(split_page)
                        
                        corrected_page = advanced_rotation_correction(split_page)
                        
                        # Final enhancement for high quality
                        if args.quality == 'high':
                            corrected_page = enhance_image_quality(corrected_page)
                        
                        # Save processed image if requested
                        if args.save_images:
                            img_filename = f"page_{page_num}_{j+1}_processed.png"
                            cv2.imwrite(img_filename, corrected_page)
                            print(f"    Saved processed image: {img_filename}")
                        
                        response = process_ocr(corrected_page)
                        
                        markdown_content = f"# Page {page_num}.{j+1}\n\n"
                        for ocr_page in response.pages:
                            cleaned_text = clean_ocr_text(ocr_page.markdown)
                            markdown_content += cleaned_text + "\n\n"
                        
                        all_results.append(markdown_content.strip())
                else:
                    print(f"  Single page detected on page {page_num}...")
                    
                    # Apply preprocessing
                    if args.quality == 'high':
                        image = preprocess_image(image)
                    
                    corrected_page = advanced_rotation_correction(image)
                    
                    # Final enhancement for high quality
                    if args.quality == 'high':
                        corrected_page = enhance_image_quality(corrected_page)
                    
                    # Save processed image if requested
                    if args.save_images:
                        img_filename = f"page_{page_num}_processed.png"
                        cv2.imwrite(img_filename, corrected_page)
                        print(f"    Saved processed image: {img_filename}")
                    
                    response = process_ocr(corrected_page)
                    
                    markdown_content = f"# Page {page_num}\n\n"
                    for ocr_page in response.pages:
                        cleaned_text = clean_ocr_text(ocr_page.markdown)
                        markdown_content += cleaned_text + "\n\n"
                    
                    all_results.append(markdown_content.strip())
            
            # Combine all results
            final_content = "\n\n---\n\n".join(all_results)
            
        else:
            # Process as single image
            print("Processing image...")
            results = process_single_image(input_path)
            final_content = "\n\n---\n\n".join(results)
        
        # Generate output filename
        if args.output:
            output_file = args.output
        else:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            quality_suffix = f"_{args.quality}" if args.quality != 'balanced' else ""
            output_file = f"{base_name}_enhanced{quality_suffix}_ocr.md"
        
        # Save to markdown file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_content)
        
        print(f"\nEnhanced OCR results saved to: {output_file}")
        print(f"Total content length: {len(final_content)} characters")
        print(f"Processing quality: {args.quality}")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()