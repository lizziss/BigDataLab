from src.core.job.reducer import Reducer

class VowelRatioReducer(Reducer):
    def reduce(self, key, values, emit):
        total_vowels = 0
        total_consonants = 0
        
        for counts in values:
            total_vowels += counts[0]
            total_consonants += counts[1]
            
        total_letters = total_vowels + total_consonants
        
        if total_letters == 0:
            return

        vowel_pct = (total_vowels / total_letters) * 100
        consonant_pct = (total_consonants / total_letters) * 100
        
        result_string = (
            f"{vowel_pct:.2f}% голосних, "
            f"{consonant_pct:.2f}% приголосних"
        )
        
        emit(f"{key} символів", result_string)