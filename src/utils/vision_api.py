import io
import os
from google.cloud import vision
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class VisionAPIClient:
    def __init__(self):
        """Initialize the Google Cloud Vision API client"""
        self.client = vision.ImageAnnotatorClient()

    def detect_text(self, image_path):
        """
        Detects text in an image using Google Cloud Vision API

        Args:
            image_path (str): Path to the image file

        Returns:
            list: List of detected text blocks
        """
        # Read the image file
        with io.open(image_path, 'rb') as image_file:
            content = image_file.read()

        # Create an image instance
        image = vision.Image(content=content)

        # Perform text detection
        response = self.client.text_detection(image=image)

        if response.error.message:
            raise Exception(f"Error detecting text: {response.error.message}")

        # Extract text annotations
        texts = response.text_annotations

        if not texts:
            return []

        # Return the full text (first annotation contains all text)
        return texts[0].description if texts else ""

    def detect_document(self, image_path):
        """
        Detects document text in an image using Google Cloud Vision API
        More appropriate for dense text like notebooks

        Args:
            image_path (str): Path to the image file

        Returns:
            list: List of detected text blocks with their bounding boxes
        """
        # Read the image file
        with io.open(image_path, 'rb') as image_file:
            content = image_file.read()

        # Create an image instance
        image = vision.Image(content=content)

        # Perform document text detection
        response = self.client.document_text_detection(image=image)

        if response.error.message:
            raise Exception(
                f"Error detecting document text: {response.error.message}")

        # Process the response
        results = []
        for page in response.full_text_annotation.pages:
            for block in page.blocks:
                block_text = ""
                for paragraph in block.paragraphs:
                    for word in paragraph.words:
                        word_text = ''.join(
                            [symbol.text for symbol in word.symbols])
                        block_text += word_text + " "

                # Get bounding box
                vertices = block.bounding_box.vertices
                box = {
                    "top_left": (vertices[0].x, vertices[0].y),
                    "top_right": (vertices[1].x, vertices[1].y),
                    "bottom_right": (vertices[2].x, vertices[2].y),
                    "bottom_left": (vertices[3].x, vertices[3].y)
                }

                results.append({
                    "text": block_text.strip(),
                    "bounding_box": box
                })

        return results
