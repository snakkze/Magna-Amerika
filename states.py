import os

def create_state_files(input_file_path, output_folder, start_id=130):
    """
    Reads state names from an input file and creates formatted state files.

    Args:
        input_file_path (str): The path to the input file containing state names.
        output_folder (str): The path to the folder where the new files will be created.
        start_id (int): The starting ID for the state files.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")

    try:
        with open(input_file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: Input file '{input_file_path}' not found.")
        return

    current_id = start_id

    for line in lines:
        state_name = line.strip()
        if not state_name:
            continue

        file_content = f"""state={{
    id={current_id}
    name="STATE_{current_id}"

    history={{
        owner = USA
        add_core_of = USA
    }}
    provinces={{
        100
    }}
    manpower=100
    state_category = rural
    buildings_max_level_factor=1.000
    local_supplies=0.000
}}"""
        
        # Replace problematic characters for file names
        sanitized_state_name = state_name.replace("/", "-")
        
        file_name = f"{current_id}-{sanitized_state_name}.txt"
        file_path = os.path.join(output_folder, file_name)

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(file_content)
            print(f"Created file: {file_path}")
            current_id += 1
        except Exception as e:
            print(f"Error creating file {file_path}: {e}")

if __name__ == "__main__":
    # Define the paths for the input file and the output folder
    input_file_name = 'states.txt'
    output_folder_name = 'states_output'

    # Run the function
    create_state_files(input_file_name, output_folder_name)
    print("\nScript finished.")