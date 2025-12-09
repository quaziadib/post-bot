#!/bin/bash

# Batch OCR Processing Script
# Processes all PDFs in data-pdf folder

echo "================================================================================================"
echo "Batch OCR Processor for Pakistan Post Office Manuals"
echo "================================================================================================"

# Create output directory
mkdir -p ocr_output

# Count total PDFs
total=$(find data-pdf -name "*.pdf" | wc -l)
current=0

echo ""
echo "Found $total PDF files to process"
echo ""

# Process each PDF
for pdf_file in data-pdf/*.pdf; do
    current=$((current + 1))

    # Get base filename
    filename=$(basename "$pdf_file")
    basename="${filename%.pdf}"
    output_file="ocr_output/${basename}_ocr.md"

    echo "================================================================================================"
    echo "[$current/$total] Processing: $filename"
    echo "================================================================================================"

    # Check if already processed
    if [ -f "$output_file" ]; then
        echo "[SKIP] Output already exists: $output_file"
        echo ""
        continue
    fi

    # Run OCR
    echo "Running OCR..."
    start_time=$(date +%s)

    if python src/ocr_system/footnote_enhanced_ocr.py "$pdf_file" -o "$output_file"; then
        end_time=$(date +%s)
        elapsed=$((end_time - start_time))
        echo ""
        echo "[SUCCESS] Completed in $elapsed seconds"
        echo "[SUCCESS] Output saved to: $output_file"
    else
        echo ""
        echo "[ERROR] Failed to process $filename"
        echo "[ERROR] Check error logs"
    fi

    echo ""
done

echo "================================================================================================"
echo "Batch processing completed!"
echo "Results saved to: ocr_output/"
echo "================================================================================================"
