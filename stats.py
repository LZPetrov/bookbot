def get_num_strings(text):
	dictionary = dict()
	with open(text) as p:
		whole_txt = p.read()
		string = whole_txt.lower()
		for i in range(len(string)):
			if string[i] not in dictionary:
				dictionary[string[i]] = 1
			else:
				dictionary[string[i]] += 1
	return dictionary

def sort_on(items):
    return items["num"]

def get_num_words(text):
	with open(text) as f:
		word_list = f.read()
		words = word_list.split()
		return len(words)

def sort_list(in_dict):
    new_list = list()
    temp_list = list()
    temp_dict = dict()
    for i in in_dict:
        temp_dict["name"] = i
        temp_dict["num"] = in_dict[i]
        new_list.append(temp_dict)
        temp_dict = dict()
    new_list.sort(reverse=True,key=sort_on)
    return_dict = dict()
    for i in new_list:
        temp_list.append(f"{i['name']}: {i['num']}")
    return temp_list

def text_characteristics (text):
    total_number_of_words = get_num_strings(text)
    total_num_strings = get_num_words(text)
    print(f"Found {total_num_strings} total words")
    dict_of_dictionary = get_num_strings(text)
    sorted_list = sort_list(dict_of_dictionary)
    for i in sorted_list:
        print(f"{i}")


