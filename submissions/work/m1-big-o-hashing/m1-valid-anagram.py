def is_anagram(s, t):
    # Count each letter of s, then take away each letter of t.
  
        if len(s) != len(t):
            return False
        freq = {}
        for char in s:
            if char in freq:
                freq[char] +=1
            else:
                freq[char] =1
        for char in t:
            if char in freq:
                freq[char] -=1
            else:
                return False
        for value in freq.values():
            if value !=0:
                return  False
        return  True        

    


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
