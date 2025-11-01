import threading
import time

def transform(lines, output_file, thread_number):
    """
    Lower to upper case and store the result
    """
    res = []
    for line in lines:
        res.append(line.upper())
    write_file(output_file + "_" + str(thread_number), res)


def read_file(file_name):
    """
    read a file
    """
    with open(file_name, "r", encoding="utf-8") as f:
        return f.readlines()


def write_file(file_name, content):
    """
    Write file
    """
    with open(file_name, "w", encoding="utf-8") as f:
        f.writelines(content)


def main():
    print("--Start transforming a file")

    start_time = time.time()
    input_file = "resources/input.txt"
    output_file = "resources/multithread_no_sync/output.txt"


    lines = read_file(input_file)
    nb_threads = 4

    threads = []

    # divide the lines in nb_threads blocks
    size_bloc = len(lines) // nb_threads
    blocs = [lines[i:i + size_bloc] for i in range(0, len(lines), size_bloc)]

    # Create and start threads


    process_creation_time = time.time() - start_time
    print(f"--Threads creation time: {process_creation_time:.6f} seconds")

    # Wait the threads to finish
    count = 0
    for bloc in blocs:
        thread = threading.Thread(target=transform, args=(bloc,output_file, count))
        threads.append(thread)
        thread.start()
        count += 1

    execution_time = time.time() - start_time

    print(f"--Execution time: {execution_time:.6f} seconds")
    print(f"--Core execution time: {execution_time - process_creation_time:.6f} seconds")

if __name__ == "__main__":
    main()
