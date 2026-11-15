# End-of-Day Sales Notebook Digitalizer

A tool for digitalizing handwritten jewelry store sales records using Google Cloud Vision API.

## Overview

This application processes images of handwritten sales notebooks, extracts the text using Google Cloud Vision API, and converts the data into structured format (CSV) for analysis.

## Features

- Processes multiple image formats (JPG, PNG)
- Uses Google Vision API for accurate text extraction
- Converts unstructured text into structured sales data
- Exports data to CSV for further analysis

## Prerequisites

- Python 3.7+
- Google Cloud account with Vision API enabled
- Google Cloud service account credentials

## Setup

1. Clone this repository:
```
git clone <repository-url>
cd End-of-day-digitalizer
```

2. Install required dependencies:
```
pip install -r requirements.txt
```

3. Set up Google Cloud Vision API:
   - Create a project in Google Cloud Console
   - Enable the Vision API
   - Create a service account and download the JSON credentials file
   - Set the path to your credentials file in `.env` (copy from `.env.example`)

4. Create a `.env` file:
```
cp .env.example .env
```

5. Edit the `.env` file and update the path to your Google Cloud credentials:
```
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your-credentials.json
```

## Usage

### Processing a single image

```
python src/main.py --input path/to/your/image.jpg --output data/processed_data
```

### Processing all images in a directory

```
python src/main.py --input data/raw_images --output data/processed_data
```

### Using default directories

Place your images in the `data/raw_images` folder and run:

```
python src/main.py
```

The processed data will be saved to `data/processed_data`.

## Customization

The text extraction and data processing logic can be customized based on your specific notebook format:

- Edit `src/utils/data_processor.py` to adjust how text is parsed into structured data
- Modify the regex patterns in `parse_sales_record()` to match your specific date or price formats

## Results

After processing, you'll find:
- Individual CSV files for each processed image
- A combined CSV with all processed records
- Raw text files for debugging extraction issues

## Spatial Analysis

The system has been upgraded to use spatial information (bounding boxes) from OCR results, which significantly improves data extraction accuracy:

### Key Improvements:

1. **Layout-Aware Processing:** Instead of relying only on text sequence, the processor now analyzes the 2D layout of the page:
   - Day names are identified in the left column
   - Values are detected in middle and right columns
   - Visual alignment is used to associate values with the correct days

2. **Column Detection:** The system automatically identifies the column structure of each ledger page:
   - Analyzes x-coordinates of all text blocks
   - Determines ranges for day name, value1, and value2 columns
   - Adapts to different page layouts automatically

3. **Row Association:** Values are associated with days based on their vertical alignment:
   - Text blocks with similar y-coordinates are grouped into rows
   - Adaptive tolerance handles variations in line spacing
   - More accurate than previous line index-based association

4. **Multi-Day Block Processing:** Text blocks containing multiple day entries are now parsed more effectively:
   - Extracts all days from multi-day blocks
   - Creates separate records for each day
   - Preserves association with values where possible

### Results:

The spatial analysis approach has significantly increased both the quantity and quality of extracted records:
- Number of extracted records increased by over 3x
- Improved canonical day name mapping
- Better value assignment to correct columns
- More accurate handling of complex page layouts

## License

MIT 