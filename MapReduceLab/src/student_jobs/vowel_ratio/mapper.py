import re
from src.core.job.mapper import Mapper

class VowelRatioMapper(Mapper):
    def map(self, record, emit):
        text = str(record).lower()
        
        words = re.findall(r'[a-zа-яіїєґ]+', text)
        
        vowels_set = set("aeiouyаеєиіїоуюя")
        
        for word in words:
            length = len(word)
            if length == 0:
                continue

            vowel_count = 0
            for char in word:
                if char in vowels_set:
                    vowel_count += 1
            
            consonant_count = length - vowel_count
            
            emit(length, [vowel_count, consonant_count])