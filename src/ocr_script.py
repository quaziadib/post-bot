import argparse
import base64
import os
from dotenv import load_dotenv
from mistralai import Mistral

load_dotenv()


def image_to_base64(image_path):
    """Convert local image file to base64 string."""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except Exception as e:
        raise ValueError(f"Failed to process image: {e}")


def process_ocr(image_path):
    """Process OCR using Mistral API."""
    api_key = os.getenv('MISTRAL_API_KEY')
    if not api_key:
        raise ValueError("MISTRAL_API_KEY environment variable not set")

    client = Mistral(api_key=api_key)
    base64_image = image_to_base64(image_path)

    ocr_response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "image_url",
            "image_url": f"data:image/png;base64,{base64_image}"
        },
        include_image_base64=False
    )
    return ocr_response
def main():
    parser = argparse.ArgumentParser(description="OCR local image using Mistral API")
    parser.add_argument('image_path', help='Path to the local image file')
    args = parser.parse_args()

    try:
        response = process_ocr(args.image_path)
        
        # Generate output filename based on input image
        base_name = os.path.splitext(os.path.basename(args.image_path))[0]
        output_file = f"{base_name}_ocr.md"
        
        # Collect all markdown content
        markdown_content = ""
        for page in response.pages:
            markdown_content += page.markdown + "\n\n"
        
        # Save to markdown file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(markdown_content.strip())
        
        print(f"OCR results saved to: {output_file}")
        print("\nContent:")
        print(markdown_content.strip())
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()