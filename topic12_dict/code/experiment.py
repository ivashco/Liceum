data = {"b": 3, "a": 1, "c": 2}
print(sorted(data, key=data.get))
sorted_dict = [(k, data[k]) for k in sorted(data, key=data.get)]
print(data)
print(sorted_dict)