import re
from src.core.job.mapper import Mapper

class WordCountMapper(Mapper):
   def map(self, record, emit):
        text = str(record)
        
        words = re.findall(r'\w+', text)
        
        for word in words:
            if len(word) > 5:
                emit(word.lower(), 1)