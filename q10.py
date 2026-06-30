def merge_files(file_list, output_file):
    seen = set()

    with open(output_file, "w") as out:
        for file in file_list:
            if file in seen:
                continue
            seen.add(file)

            with open(file, "r") as f:
                out.write(f.read() + "\n")