import os
import subprocess

def run_python_file(
        working_directory: str, file_path: str, args: list[str] | None = None
    ) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)
        output = ""
        command_process = subprocess.run(command, cwd=os.path.dirname(target_file), text=True, timeout=30, capture_output=True)
        if command_process.returncode != 0:
            output += f'Process exited with code {command_process.returncode}'
        if not command_process.stdout and not command_process.stderr:
            output += f'No output produced'
        else:
            output += f'STDOUT: {command_process.stdout}' if command_process.stdout else f'STDERR: {command_process.stderr}'
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"