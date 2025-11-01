import multiprocessing
import time
import os

def transform(lines, output, process_number):
    """
    From lower to upper case and write the result in file
    """
    result = []
    for line in lines:
        # TODO lower to upper conversion
        result.append(line.upper())

    write_file(output + "_" + str(process_number), result)


def read_file(file_name):
    """
    Read file and returns lines
    :param nom_fichier:
    :return: lines as list
    """
    with open(file_name, "r", encoding="utf-8") as f:
        return f.readlines()


def write_file(file_name, content):
    """
    Write a file
    """
    with open(file_name, "w", encoding="utf-8") as f:
        for line in content:
            f.write(line + "\n")


def main():
    print("Start transforming a file\n")

    start_time = time.time()
    input_file = "resources/input.txt"
    output_file = "resources/multiprocess_no_sync/output"
    # Number of processes to create
    nb_process = 4

    lines = read_file(input_file)

    # divide the lines in nb_process blocks
    size_bloc = len(lines) // nb_process
    blocs = [lines[i:i + size_bloc] for i in range(0, len(lines), size_bloc)]

    processes = []

    # Create and launch the processes
    count = 0
    for bloc in blocs:
        process = multiprocessing.Process(target=transform, args=(bloc,output_file, count))
        processes.append(process)
        process.start()
        count += 1
        # create and start processses


    # time spent to create a process
    process_creation_time = time.time() - start_time
    print(f"--Process creation time: {process_creation_time:.6f} seconds")

    # wait the end of all processes
    for process in processes:
        process.join()

    # compute execution time
    execution_time = time.time() - start_time

    print(f"--Execution time: {execution_time:.6f} seconds")
    print(f"--Core execution time: {execution_time - process_creation_time:.6f} seconds")


if __name__ == "__main__":
    main()