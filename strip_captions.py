import sys

def strip_captions(file_name):
    lines = file_to_lines(file_name)
    stripped = strip_lines(lines)

    output = ""
    output_file_name = file_name[:-4] + ".txt"

    for l in stripped:
        output = output + l + '\n'

    with open(output_file_name, 'w') as f:
        f.write(output)

def file_to_lines(file_name):
    file = open(file_name)
    lines = file.read().split('\n')
    file.close()
    return lines

def strip_lines(lines):
    output = remove_blank_lines(lines)
    output = remove_timestamps(output)
    output = remove_counter(output)
    return output

def remove_blank_lines(lines):
    output = []
    for l in lines:
        if l != '':
            output.append(l)
    return output

def remove_timestamps(lines):
    output = []
    for l in lines:
        if not "-->" in l:
            output.append(l)
    return output

def remove_counter(lines, invert = False):
    output = []
    counter = True
    if invert:
        counter = False
    for l in lines:
        if counter:
            counter = False
        else:
            counter = True
            output.append(l)
    return output

if __name__ == "__main__":
    file_name = sys.argv[1]
    strip_captions(file_name)