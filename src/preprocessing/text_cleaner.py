
## Text Cleaner - Bilingual ##

import re
import logging

from config.settings import (
    REMOVE_ARABIC_TEXT
)

logger = logging.getLogger(__name__)


class TextCleaner:

    def clean(self, document):

        text = document.content

        if REMOVE_ARABIC_TEXT:

            text = re.sub(
                r'[\u0600-\u06FF]',
                '',
                text
            )

            text = re.sub(
                r'[\uFB50-\uFDFF]',
                '',
                text
            )

            text = re.sub(
                r'[\uFE70-\uFEFF]',
                '',
                text
            )

            text = re.sub(
                r'[\u200E\u200F\u202A-\u202E]',
                '',
                text
            )

        text = re.sub(
            r'[ ]+',
            ' ',
            text
        )

        text = re.sub(
            r'\n{3,}',
            '\n\n',
            text
        )

        text =  re.sub(r"^\s*Page\s+\d+\s+of\s+\d+\s*$", "", text, flags = re.IGNORECASE) 

        text = re.sub(r"^\s*CBUAE Classification:\s*Public\s*$", "", text, flags = re.IGNORECASE)

        text = re.sub(r"\n{3,}", "\n\n", text)  

        document.content = text.strip()

        return document