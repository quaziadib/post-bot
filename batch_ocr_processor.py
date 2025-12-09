#!/usr/bin/env python3
"""
Batch OCR Processor for all PDFs in data-pdf folder
Uses the footnote_enhanced_ocr.py script to process each PDF
"""

import os
import subprocess
import sys
from pathlib import Path
import time

def get_pdf_files(data_folder="data-pdf"):
    """Get all PDF files from the data folder."""
    pdf_path = Path(data_folder)
    if not pdf_path.exists():
        print(f"Error: {data_folder} directory not found")
        return []

    pdf_files = list(pdf_path.glob("*.pdf"))
    return sorted(pdf_files)

def process_pdf(pdf_path, output_dir="ocr_output"):
    """Process a single PDF file using the OCR script."""
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    # Generate output filename
    output_file = output_path / f"{pdf_path.stem}_ocr.md"

    # Check if output already exists
    if output_file.exists():
        print(f"  [!] Output already exists: {output_file}")
        response = input("  Skip this file? (y/n): ")
        if response.lower() == 'y':
            return True, "Skipped (already exists)"

    print(f"\n{'='*80}")
    print(f"Processing: {pdf_path.name}")
    print(f"Output: {output_file}")
    print(f"{'='*80}")

    # Run the OCR script
    try:
        start_time = time.time()

        cmd = [
            sys.executable,
            "src/ocr_system/footnote_enhanced_ocr.py",
            str(pdf_path),
            "-o",
            str(output_file)
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        elapsed_time = time.time() - start_time

        if result.returncode == 0:
            print(f"\n[SUCCESS] Completed in {elapsed_time:.2f} seconds")
            print(f"Output saved to: {output_file}")
            return True, f"Success ({elapsed_time:.2f}s)"
        else:
            print(f"\n[ERROR] Error processing {pdf_path.name}")
            print("STDOUT:", result.stdout)
            print("STDERR:", result.stderr)
            return False, f"Error: {result.stderr[:100]}"

    except Exception as e:
        print(f"\n[ERROR] Exception occurred: {e}")
        return False, f"Exception: {str(e)[:100]}"

def main():
    """Main batch processing function."""
    print("="*80)
    print("Batch OCR Processor for Pakistan Post Office Manuals")
    print("="*80)

    # Get all PDF files
    pdf_files = get_pdf_files()

    if not pdf_files:
        print("No PDF files found in data-pdf folder")
        return

    print(f"\nFound {len(pdf_files)} PDF files to process:")
    for i, pdf in enumerate(pdf_files, 1):
        file_size_mb = pdf.stat().st_size / (1024 * 1024)
        print(f"  {i:2d}. {pdf.name} ({file_size_mb:.1f} MB)")

    print("\n" + "="*80)
    print("[WARNING] This process will take considerable time!")
    print("Large PDFs may take hours to process.")
    print("="*80)

    response = input("\nDo you want to proceed? (y/n): ")
    if response.lower() != 'y':
        print("Cancelled by user")
        return

    # Process each PDF
    results = []
    total_start_time = time.time()

    for i, pdf_file in enumerate(pdf_files, 1):
        print(f"\n\n{'#'*80}")
        print(f"# Processing file {i}/{len(pdf_files)}")
        print(f"{'#'*80}")

        success, message = process_pdf(pdf_file)
        results.append({
            'file': pdf_file.name,
            'success': success,
            'message': message
        })

        # Show progress
        completed = sum(1 for r in results if r['success'])
        print(f"\n[PROGRESS] {i}/{len(pdf_files)} processed, {completed} successful")

    # Print summary
    total_elapsed = time.time() - total_start_time
    print("\n\n" + "="*80)
    print("FINAL SUMMARY")
    print("="*80)
    print(f"Total time: {total_elapsed/60:.2f} minutes")
    print(f"Total files: {len(results)}")
    print(f"Successful: {sum(1 for r in results if r['success'])}")
    print(f"Failed: {sum(1 for r in results if not r['success'])}")
    print("\nDetailed Results:")
    for i, result in enumerate(results, 1):
        status = "[OK]" if result['success'] else "[FAIL]"
        print(f"  {i:2d}. {status} {result['file']}")
        print(f"      {result['message']}")

    print("\n" + "="*80)
    print("Batch processing completed!")
    print("="*80)

if __name__ == "__main__":
    main()
