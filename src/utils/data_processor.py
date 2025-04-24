import re
import pandas as pd
import os
from datetime import datetime


class NotebookDataProcessor:
    def __init__(self):
        """Initialize the data processor for jewelry sales records"""
        pass

    def parse_sales_record(self, text):
        """
        Parse extracted text from a sales record page

        This function attempts to identify patterns in the text such as:
        - Date of sale
        - Item descriptions
        - Prices/amounts
        - Customer info (if available)

        Args:
            text (str): The raw text extracted from an image

        Returns:
            list: List of structured records
        """
        # Split the text into lines
        lines = text.split('\n')

        # Initialize variables
        date = None
        records = []
        current_record = {}

        # Simple date pattern (can be customized based on actual format)
        date_pattern = r'(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})'

        # Price pattern
        price_pattern = r'\$?\s*(\d+(?:\.\d{2})?)'

        for line in lines:
            # Check if line contains a date
            date_match = re.search(date_pattern, line)
            if date_match:
                date = date_match.group(1)
                continue

            # Look for price patterns
            price_match = re.search(price_pattern, line)

            # Attempt to identify item descriptions and prices
            # This is a simplified approach and will need customization
            if price_match and len(line) > 3:  # Ensure it's not just a price
                price = float(price_match.group(1))

                # Extract item description (everything before the price)
                item_desc = line[:price_match.start()].strip()

                if item_desc:
                    records.append({
                        'date': date,
                        'item_description': item_desc,
                        'price': price,
                        'raw_text': line
                    })

        return records

    def save_to_csv(self, records, output_file):
        """
        Save processed records to a CSV file

        Args:
            records (list): List of record dictionaries
            output_file (str): Path to output CSV file
        """
        if not records:
            print("No records to save")
            return

        df = pd.DataFrame(records)

        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        # Save to CSV
        df.to_csv(output_file, index=False)
        print(f"Saved {len(records)} records to {output_file}")

    def process_raw_text(self, raw_text, output_file=None):
        """
        Process raw text from the Vision API into structured data

        Args:
            raw_text (str): Raw text from Vision API
            output_file (str, optional): Path to save the processed data

        Returns:
            DataFrame: Processed data
        """
        # Parse the sales records
        records = self.parse_sales_record(raw_text)

        # Convert to DataFrame
        df = pd.DataFrame(records) if records else pd.DataFrame()

        # Save to file if specified
        if output_file and not df.empty:
            self.save_to_csv(records, output_file)

        return df
