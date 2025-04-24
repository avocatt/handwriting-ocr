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

## License

MIT 