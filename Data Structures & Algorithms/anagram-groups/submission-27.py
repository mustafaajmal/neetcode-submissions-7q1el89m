class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_table = {}
        output_list = []

        for word in strs:
            original_word = word
            word = "".join(sorted(word))
            if word in hash_table:
                hash_table[word].append(original_word)
            else:
                hash_table[word] = [original_word]
        
        for values in hash_table.values():
            output_list.append(values)

        return output_list