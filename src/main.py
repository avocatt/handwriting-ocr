import os
import argparse
from dotenv import load_dotenv
import glob
import pandas as pd
from datetime import datetime
import logging

# Import our custom modules
from utils.vision_api import VisionAPIClient
from utils.data_processor import NotebookDataProcessor

# Load environment variables
load_dotenv()


def process_single_image(image_path, output_dir, vision_client, data_processor):
    """
    Process a single image and save the extracted data

    Args:
        image_path (str): Path to the image file
        output_dir (str): Directory to save processed data
        vision_client: Instance of VisionAPIClient
        data_processor: Instance of NotebookDataProcessor

    Returns:
        DataFrame: Processed data
    """
    print(f"Processing image: {image_path}")

    # Extract filename without extension for output naming
    filename = os.path.splitext(os.path.basename(image_path))[0]
    output_file = os.path.join(output_dir, f"{filename}_processed.csv")

    # Extract text using Google Vision API (document mode for notebooks)
    try:
        # Get document blocks with bounding boxes
        document_blocks = vision_client.detect_document(image_path)

        # Process and structure the data using document blocks directly
        processed_data = data_processor.process_document_blocks(
            document_blocks, output_file)

        # Save raw text for debugging
        raw_text_file = os.path.join(output_dir, f"{filename}_raw_text.txt")
        # Reconstruct full_text from blocks for the raw text file, if needed, or store block structure
        full_text_for_raw_file = "\n".join(
            [block["text"] for block in document_blocks])
        with open(raw_text_file, "w", encoding="utf-8") as f:
            f.write(full_text_for_raw_file)
            # Optionally, could save the json of document_blocks for deeper debugging
            # import json
            # with open(os.path.join(output_dir, f"{filename}_blocks.json"), "w") as jf:
            #    json.dump(document_blocks, jf, indent=2)

        return processed_data

    except Exception as e:
        print(f"Error processing {image_path}: {str(e)}")
        return pd.DataFrame()


def process_directory(input_dir, output_dir):
    """
    Process all images in a directory

    Args:
        input_dir (str): Directory containing images
        output_dir (str): Directory to save processed data
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Initialize clients
    vision_client = VisionAPIClient()
    data_processor = NotebookDataProcessor()

    # Get all image files
    image_extensions = ["jpg", "JPG", "jpeg", "JPEG", "png", "PNG"]
    image_files = []
    for ext in image_extensions:
        image_files.extend(glob.glob(os.path.join(input_dir, f"*.{ext}")))

    if not image_files:
        print(f"No image files found in {input_dir}")
        return

    print(f"Found {len(image_files)} images to process")

    # Process each image
    all_data = []
    for image_path in image_files:
        processed_data = process_single_image(
            image_path, output_dir, vision_client, data_processor
        )

        if not processed_data.empty:
            all_data.append(processed_data)

    # Combine all data into a single DataFrame
    if all_data:
        combined_df = pd.concat(all_data, ignore_index=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        combined_output = os.path.join(
            output_dir, f"combined_data_{timestamp}.csv")
        combined_df.to_csv(combined_output, index=False)

        print(f"Combined data saved to {combined_output}")
        print(f"Total records processed: {len(combined_df)}")


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Process handwritten sales notebooks with Google Vision API")
    parser.add_argument("--input", type=str,
                        help="Input image file or directory")
    parser.add_argument("--output", type=str,
                        help="Output directory for processed data")

    args = parser.parse_args()

    # Get paths from arguments or environment variables
    input_path = args.input or os.getenv("INPUT_IMAGES_DIR", "data/raw_images")
    output_dir = args.output or os.getenv(
        "OUTPUT_DATA_DIR", "data/processed_data")

    # Check if input is a file or directory
    if os.path.isfile(input_path):
        # Process single file
        vision_client = VisionAPIClient()
        data_processor = NotebookDataProcessor()
        process_single_image(input_path, output_dir,
                             vision_client, data_processor)
    elif os.path.isdir(input_path):
        # Process all images in directory
        process_directory(input_path, output_dir)
    else:
        print(f"Input path {input_path} does not exist")


if __name__ == "__main__":
    main()
