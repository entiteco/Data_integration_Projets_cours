import threading
import time

def transform(lines, result, index):
    """
    Lower to upper case and store the result
    """
    result = []
    for line in lines:
        result.append(line.upper())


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
    output_file = "resources/multithread_sync/output.txt"


    lines = read_file(input_file)
    nb_threads = 4

    threads = []
    results = [None] * nb_threads

    # divide the lines in nb_threads blocks
    size_bloc = len(lines) // nb_threads
    blocs = [lines[i:i + size_bloc] for i in range(0, len(lines), size_bloc)]

    # Create and start threads
    count = 0
    for bloc in blocs:
        thread = threading.Thread(target=transform, args=(bloc,output_file, count))
        threads.append(thread)
        thread.start()
        count += 1

    # Compute the thread creation time
    process_creation_time = time.time() - start_time
    print(f"--Threads creation time: {process_creation_time:.6f} seconds")

    # Wait the threads to finish
    for thread in threads:
        thread.join()

    # Merge results and write the output
    final_result = []
    for result_chunk in results:
        if result_chunk is not None:
            final_result.extend(result_chunk)
    
    write_file(output_file, final_result)

    execution_time = time.time() - start_time

    print(f"--Execution time: {execution_time:.6f} seconds")
    print(f"--Core execution time: {execution_time - process_creation_time:.6f} seconds")

if __name__ == "__main__":
    main()
