# ft_package

A sample test package.

## Installation

    pip install ./dist/ft_package-0.0.1-py3-none-any.whl

## Usage

    from ft_package import count_in_list

    print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
    print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
