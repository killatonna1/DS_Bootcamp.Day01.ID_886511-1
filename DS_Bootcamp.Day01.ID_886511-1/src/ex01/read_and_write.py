def convert_csv_to_tsv(input_file, output_file):
    with open(input_file, "r", encoding ="utf-8") as csv_file:
        with open(output_file, "w", encoding="utf-8") as tsv_file:
            for line in csv_file:
                in_quotes = False
                new_line = []
                for char in line:
                    if char == '"':
                        in_quotes = not in_quotes
                    elif char == ',' and not in_quotes:
                        char = '\t'
                    new_line.append(char)
                tsv_file.write(''.join(new_line))
                
if __name__ == '__main__':
    convert_csv_to_tsv('src/ex01/ds.csv', 'src/ex01/ds.tsv')
