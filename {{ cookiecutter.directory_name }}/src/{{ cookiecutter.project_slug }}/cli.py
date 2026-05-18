import {{ cookiecutter.project_slug }} as project


def main():
    print(
        f"CLI {project.__name__} v{project.__version__}"
    )
    print("Hello, world!")
