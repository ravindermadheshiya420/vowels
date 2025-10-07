#extracts only the names or worsds which contain at list one vowel (a, e, i, o, u)  and without vowel for the list 


words = [ "Ravinder", "kartik", "aniket", "prince", "gautom", "car", "rhythm", "sky", "fly", "try",
    "moon", "star", "cloud", "dream", "world", "python", "code", "task", "lamp", "breeze",
    "school", "train", "desk", "phone", "plant", "grass", "bird", "song", "truth", "myth"]
vowel = "aeiouAEIOU"
name_with_vowel = [name for name in words   if any (v in name for v in vowel)]
name_without_vowel = [ name for name in words if all ( v not in name for v in vowel)]
print("Name containing at least one vowel ")
print(name_with_vowel)
print("Name without vowel", name_without_vowel)
