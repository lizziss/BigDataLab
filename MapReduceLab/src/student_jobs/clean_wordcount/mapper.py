import re
from src.core.job.mapper import Mapper

class CleanWordCountMapper(Mapper):
    def map(self, record, emit):
        text = str(record)
        
        words = re.findall(r'\w+', text)
        
        for word in words:
            emit(word.lower(), 1)