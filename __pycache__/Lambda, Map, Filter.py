list1 = ["java", "SQL", "HTML", "javascript", "PHP", "GO", "Rust", "C#", "Ruby"]
vowels = "aeiouAEIOU"
res = list(filter(lambda x: any(ch in vowels for ch in x), list1))
print(res)