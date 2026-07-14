import re


class StructureCleaner:

    def clean(self, text):

        # Remove figure captions
        text = re.sub(r'Fig\.\s*\d+.*?(?=\n|$)', ' ', text)

        # Remove table captions
        text = re.sub(r'TABLE\s+[IVXLC0-9]+.*?(?=\n|$)', ' ', text)

        # Remove page numbers
        text = re.sub(r'^\s*\d+\s*$', ' ', text, flags=re.MULTILINE)

        # Remove citation markers
        text = re.sub(r'\[[0-9,\-\s]+\]', ' ', text)

        # Remove repeated long numeric sequences
        text = re.sub(
            r'(\d+(\.\d+)?\s+){6,}',
            ' ',
            text
        )

        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)

        return text.strip()