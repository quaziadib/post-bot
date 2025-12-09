#!/usr/bin/env python3
"""
Automated Batch OCR Processor for all PDFs in data-pdf folder
Runs without user interaction - processes all files automatically
"""

import os
import subprocess
import sys
from pathlib import Path
import time
import json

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
        print(f"  [SKIP] Output already exists: {output_file}")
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

            # Save error log
            error_log = output_path / f"{pdf_path.stem}_error.log"
            with open(error_log, 'w', encoding='utf-8') as f:
                f.write(f"Error processing: {pdf_path}\n")
                f.write(f"Return code: {result.returncode}\n")
                f.write(f"\nSTDOUT:\n{result.stdout}\n")
                f.write(f"\nSTDERR:\n{result.stderr}\n")

            return False, f"Error: {result.stderr[:100]}"

    except Exception as e:
        print(f"\n[ERROR] Exception occurred: {e}")
        return False, f"Exception: {str(e)[:100]}"

def save_progress(results, output_dir="ocr_output"):
    """Save progress to a JSON file."""
    progress_file = Path(output_dir) / "processing_progress.json"
    with open(progress_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)

def main():
    """Main batch processing function."""
    print("="*80)
    print("Automated Batch OCR Processor for Pakistan Post Office Manuals")
    print("="*80)

    # Get all PDF files
    pdf_files = get_pdf_files()

    if not pdf_files:
        print("No PDF files found in data-pdf folder")
        return

    print(f"\nFound {len(pdf_files)} PDF files to process:")
    total_size_mb = 0
    for i, pdf in enumerate(pdf_files, 1):
        file_size_mb = pdf.stat().st_size / (1024 * 1024)
        total_size_mb += file_size_mb
        print(f"  {i:2d}. {pdf.name} ({file_size_mb:.1f} MB)")

    print(f"\nTotal size: {total_size_mb:.1f} MB")
    print("\n" + "="*80)
    print("[INFO] Starting automated processing...")
    print("[INFO] Large PDFs may take hours to process.")
    print("="*80)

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
            'message': message,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        })

        # Save progress after each file
        save_progress(results)

        # Show progress
        completed = sum(1 for r in results if r['success'])
        failed = sum(1 for r in results if not r['success'] and 'Skipped' not in r['message'])
        skipped = sum(1 for r in results if 'Skipped' in r['message'])

        elapsed = (time.time() - total_start_time) / 60
        print(f"\n[PROGRESS] {i}/{len(pdf_files)} processed in {elapsed:.1f} minutes")
        print(f"[PROGRESS] {completed} successful, {failed} failed, {skipped} skipped")

    # Print summary
    total_elapsed = time.time() - total_start_time
    print("\n\n" + "="*80)
    print("FINAL SUMMARY")
    print("="*80)
    print(f"Total time: {total_elapsed/60:.2f} minutes ({total_elapsed/3600:.2f} hours)")
    print(f"Total files: {len(results)}")

    successful = sum(1 for r in results if r['success'])
    failed = sum(1 for r in results if not r['success'] and 'Skipped' not in r['message'])
    skipped = sum(1 for r in results if 'Skipped' in r['message'])

    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")

    print("\nDetailed Results:")
    for i, result in enumerate(results, 1):
        if result['success']:
            status = "[OK]"
        elif 'Skipped' in result['message']:
            status = "[SKIP]"
        else:
            status = "[FAIL]"
        print(f"  {i:2d}. {status} {result['file']}")
        print(f"      {result['message']}")

    print("\n" + "="*80)
    print("Batch processing completed!")
    print(f"Results saved to: ocr_output/")
    print(f"Progress log: ocr_output/processing_progress.json")
    print("="*80)

if __name__ == "__main__":
    main()
